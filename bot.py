"""
Telegram bot for querying bus schedules in Gubkinsky.

This bot responds to the following commands:

``/start``
    Sends a greeting and brief instructions on how to use the bot.

``/help``
    Provides a list of available commands and describes how to query
    schedules.

Any other text message is treated as a bus stop name.  The bot looks up
departure times for that stop across all available routes and replies
with the nearest departures for the current day.  If no data are
available for the requested stop, a helpful error message is returned.

The bot uses long polling to receive updates from Telegram.  It is
implemented using the `requests` library only, keeping the dependencies
minimal.  Schedules are stored in the ``schedules.py`` module.

To run the bot, set the ``BOT_TOKEN`` constant below to your Telegram
bot token.  Then run this script with Python 3.7+; it will continue to
listen for messages until interrupted.  The current timezone is assumed
to be Europe/Amsterdam unless overridden by the ``TIMEZONE`` constant.
"""

from __future__ import annotations

import datetime as _dt
import logging
import os
import time
from typing import Dict, List, Tuple

import requests

from . import schedules


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# Your bot token goes here.  Replace this with your actual bot token.
BOT_TOKEN: str = os.environ.get("TELEGRAM_BOT_TOKEN", "8148550695:AAF4kf4-wUtQvTInX6aac62UefnshSonbF0")

# API endpoint template
API_URL: str = f"https://api.telegram.org/bot{BOT_TOKEN}"

# Timezone for schedule comparison.  Buses in Gubkinsky run two hours
# ahead of Moscow time (UTC+5).  By default we assume the
# Asia/Yekaterinburg timezone, which is UTC+5.  If you deploy the bot
# in a different region you can override this via the ``TIMEZONE``
# environment variable (e.g. ``Europe/Amsterdam`` for UTC+2).
TIMEZONE: str = os.environ.get("TIMEZONE", "Asia/Yekaterinburg")


def _parse_time_to_today(time_str: str, tz: _dt.tzinfo) -> _dt.datetime:
    """Convert a ``HH:MM`` string into a datetime object for today.

    This helper attaches today's date to the time and localizes it to the
    specified timezone.  If the given time is earlier than now, the resulting
    datetime may still be in the future if the comparison date is handled
    outside this function.

    Parameters
    ----------
    time_str : str
        Departure time in ``HH:MM`` format.
    tz : tzinfo
        Timezone object.

    Returns
    -------
    datetime
        A timezone‑aware datetime for today with the provided time.
    """
    hour, minute = map(int, time_str.split(":"))
    now = _dt.datetime.now(tz)
    dt = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    return dt


def get_nearest_departures(stop_name: str, count: int = 3) -> List[Tuple[str, str]]:
    """Compute the nearest upcoming departures for a given stop.

    Parameters
    ----------
    stop_name : str
        Name of the stop (case‑insensitive).
    count : int, optional
        Number of upcoming departures to return (default is 3).

    Returns
    -------
    list of (str, str)
        A list of tuples ``(route, time_str)`` sorted by soonest
        departure.  ``time_str`` is in ``HH:MM`` format.  If the stop is
        unknown or no upcoming departures remain for today, an empty list
        is returned.
    """
    import zoneinfo

    tz = zoneinfo.ZoneInfo(TIMEZONE)
    now = _dt.datetime.now(tz)

    departures: List[Tuple[str, str]] = []
    stop_data = schedules.get_departure_times_for_stop(stop_name)
    for route, times in stop_data.items():
        for t_str in times:
            dep_dt = _parse_time_to_today(t_str, tz)
            # Only consider departures later than now
            if dep_dt >= now:
                departures.append((route, t_str))
    # Sort by time
    departures.sort(key=lambda x: x[1])
    return departures[:count]


def send_message(chat_id: int, text: str) -> None:
    """Send a plain text message to the specified Telegram chat."""
    url = f"{API_URL}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    try:
        resp = requests.post(url, json=payload, timeout=10)
        if resp.status_code != 200:
            logging.error("Failed to send message: %s", resp.text)
    except Exception as exc:
        logging.error("Error sending message: %s", exc)


def handle_update(update: Dict) -> None:
    """Process a single incoming update from Telegram."""
    message = update.get("message")
    if not message:
        return
    chat_id = message["chat"]["id"]
    text = message.get("text", "").strip()
    if not text:
        return
    # Handle commands
    if text.startswith("/start"):
        greeting = (
            "Здравствуйте! Я бот для расписания автобусов. "
            "Пожалуйста, отправьте название остановки, и я покажу ближайшие "
            "рейсы. Используйте команду /help для помощи."
        )
        send_message(chat_id, greeting)
        return
    if text.startswith("/help"):
        help_msg = (
            "Доступные команды:\n"
            "/start – начать диалог и получить приветствие.\n"
            "/help – посмотреть эту справку.\n\n"
            "Чтобы узнать время отправления автобусов, отправьте в чат название "
            "остановки (например, 'Олимп' или 'Привокзальная')."
        )
        send_message(chat_id, help_msg)
        return
    # Otherwise treat input as stop name
    departures = get_nearest_departures(text)
    if not departures:
        known = ", ".join(sorted(schedules.find_stop_names()))
        err = (
            f"К сожалению, я не нашёл данных для остановки '{text}'.\n"
            f"Доступные остановки: {known}"
        )
        send_message(chat_id, err)
        return
    # Format reply
    lines = [f"Ближайшие отправления от '{text.title()}':"]
    for route, t in departures:
        lines.append(f"Маршрут {route[-1]} – {t}")
    send_message(chat_id, "\n".join(lines))


def run_bot() -> None:
    """Main loop: continuously poll Telegram for new updates."""
    logging.info("Bot starting. Polling Telegram for updates…")
    offset = 0
    while True:
        try:
            resp = requests.get(
                f"{API_URL}/getUpdates",
                params={"offset": offset, "timeout": 30},
                timeout=35,
            )
            if resp.status_code != 200:
                logging.error("getUpdates failed: %s", resp.text)
                time.sleep(5)
                continue
            data = resp.json()
            for update in data.get("result", []):
                offset = update["update_id"] + 1
                handle_update(update)
        except Exception as exc:
            logging.exception("Error in main loop: %s", exc)
            time.sleep(5)


if __name__ == "__main__":
    run_bot()