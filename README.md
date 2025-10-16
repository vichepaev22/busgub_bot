# Bus Gub Bot

This repository contains a simple Telegram bot for residents of
Gubkinsky.  The bot helps passengers find the nearest bus departures
from a specified stop.  It is built around a static schedule and
supports a couple of handy commands.

## Features

* `/start` &mdash; sends a welcome message with a short description.
* `/help` &mdash; shows available commands and how to use the bot.
* Plain text query &mdash; treat the message as a bus stop name and
  return the next departures (by default three) for that stop across
  all supported routes.

The schedules are defined in [`schedules.py`](schedules.py).  Only
routes 6 and 8 have been fully transcribed as an example.  Other
routes can be added by extending the `BUS_SCHEDULES` dictionary.

## Running locally

1. Install Python 3.7 or later and install dependencies:

   ```bash
   pip install requests
   ```

2. Create a Telegram bot via BotFather and obtain a token.

3. Export the token and optional timezone to environment variables or
   edit the `BOT_TOKEN` constant in `bot.py`:

   ```bash
   export TELEGRAM_BOT_TOKEN=123456:ABCDEF...
   export TIMEZONE=Europe/Yekaterinburg  # optional
   python -m busgub_bot.bot
   ```

4. Start chatting with your bot in Telegram.  Send a stop name such
   as “Олимп” or “Привокзальная” to see the next departures.

## Extending the schedule

The current schedule files cover only two routes.  To support all
routes, extract the departure times from the official timetable and
update the `BUS_SCHEDULES` dictionary in [`schedules.py`](schedules.py).
Each stop should list all departure times (without dashes) in
chronological order.  After extending the schedule, restart the bot to
pick up the changes.