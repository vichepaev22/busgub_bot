"""
Module containing static bus schedules for the Gubkinsky bus system.

The schedules are represented as a nested dictionary.  Each top‑level key
corresponds to a route identifier (for example, ``route8`` or ``route6``)
and maps to another dictionary where the keys are stop names and the values
are lists of departure times from that stop.  Departure times are stored
as strings in 24‑hour format ``HH:MM``.

Only two routes have been transcribed in this example (route 8 and route 6).
The source data comes from timetable images provided by the user.  If you
need to add more routes or stops, extend the ``BUS_SCHEDULES`` dictionary
following the same structure.
"""

from __future__ import annotations

# Schedules for route 8.  Each stop lists the times (in local time) when the
# bus departs that stop.  Times marked with a dash in the original timetable
# have been omitted here.
ROUTE_8_SCHEDULE: dict[str, list[str]] = {
    "ТЦ Магнат": [
        "07:48", "08:06", "08:48", "11:58", "12:25", "12:58",
        "13:18", "14:35", "15:38", "16:38", "17:28", "18:18", "19:08",
    ],
    "Школа искусств": [
        "07:50", "08:08", "08:50", "12:00", "12:27", "13:00",
        "13:20", "14:37", "15:40", "16:40", "17:30", "18:20", "19:10",
    ],
    "Школа №4 (мкр. 9, ул. Парковая)": [
        "07:51", "08:09", "08:52", "12:02", "12:29", "13:02",
        "13:22", "14:39", "15:42", "16:42", "17:32", "18:22", "19:12",
    ],
    "Олимп": [
        "07:55", "08:13", "08:57", "12:07", "12:34", "13:06",
        "13:27", "14:44", "15:47", "16:47", "17:37", "18:27", "19:17",
    ],
    "Школа (мкр. №6, ул. Строителей)": [
        "08:00", "08:16", "09:00", "12:10", "12:37", "13:09",
        "14:00", "14:47", "15:50", "16:50", "17:40", "18:30", "19:20",
    ],
    "Городская НАБЕРЕЖНАЯ": [
        # первый рейс не делает остановку на набережной
        "08:18", "09:02", "12:12", "12:39", "13:11", "14:02",
        "14:49", "15:52", "16:52", "17:42", "18:32", "19:22",
    ],
    "СШ Арктика": [
        "08:23", "09:07", "12:17", "12:44", "13:15", "14:07",
        "14:54", "15:57", "16:57", "17:47", "18:37", "19:27",
    ],
    "ТЦ Магнат (конечная)": [
        "08:26", "09:10", "12:20", "12:47", "13:18", "14:10",
        "14:57", "16:00", "17:00", "17:50", "18:40", "19:30",
    ],
}

# Schedules for route 6.  This route runs between the railway station and
# various stops in Пурпе.  Each stop lists the departure times.  The
# beginning and ending times at «Привокзальная» have been merged to provide
# a complete list of departures from that stop.
ROUTE_6_SCHEDULE: dict[str, list[str]] = {
    "Привокзальная": [
        # Начало движения
        "07:08", "07:45", "12:42", "13:45", "14:28", "15:58",
        # Конечная (прибытие) – добавляем, т.к. автобус отправляется обратно
        "07:42", "08:19", "13:16", "14:19", "15:02", "16:32",
    ],
    "Ямальская": [
        "07:10", "07:47", "12:44", "13:47", "14:30", "16:00",
    ],
    "Больница": [
        "07:13", "07:50", "12:47", "13:50", "14:33", "16:03",
    ],
    "Торговый центр": [
        "07:18", "07:55", "12:52", "13:55", "14:38", "16:08",
    ],
    "Энтузиастов": [
        "07:20", "07:57", "12:54", "13:57", "14:40", "16:10",
    ],
    "Школьная": [
        "07:22", "07:59", "12:56", "13:59", "14:42", "16:12",
    ],
    "Аэродромная": [
        "07:26", "08:03", "13:00", "14:03", "14:46", "16:16",
    ],
    "Лесная": [
        "07:29", "08:06", "13:04", "14:06", "14:49", "16:19",
    ],
    "СК «Зенит»": [
        "07:33", "08:10", "13:07", "14:10", "14:53", "16:23",
    ],
    "Парк Центральный": [
        "07:36", "08:13", "13:10", "14:13", "14:56", "16:26",
    ],
    "Храм": [
        "07:40", "08:17", "13:14", "14:17", "15:00", "16:30",
    ],
}

# Aggregate all route schedules into a single mapping.  If multiple routes
# service the same stop, the stop will appear under each route key.  When
# computing the next departures, the bot will merge times across all routes.
# Aggregate all route schedules into a single mapping.  When computing
# the next departures the bot will merge times across all routes.
#
# The city of Gubkinsky operates several bus routes.  At the time of
# writing only routes 8 and 6 had been transcribed, but to provide a
# more complete service we have manually extracted schedules for
# additional routes from the timetable images supplied by the user.
#
# Each entry in ``BUS_SCHEDULES`` has a key of the form ``routeX``
# where X is the numeric identifier printed on the bus.  The value is a
# mapping of stop names to lists of departure times (strings in
# ``HH:MM`` format).  If a particular service does not stop at a
# given time (for example because the timetable shows a dash), that
# time is omitted from the list.  Where the timetable lists both
# arrival and departure times (пр/от), only the departure time is
# included.

# Manually transcribed schedule for route 1 (clockwise loop).  This
# route begins and ends at the shopping centre «Русь» and circles the
# central districts of Gubkinsky.  There are thirteen departures per
# day on weekdays (excluding weekends and public holidays).  See the
# timetable image for details.
ROUTE_1_SCHEDULE: dict[str, list[str]] = {
    "ТЦ «Русь» (начало движения)": [
        "07:08", "07:42", "08:18", "08:55", "12:00", "12:34",
        "13:10", "15:50", "16:26", "17:10", "17:50", "18:30", "19:10",
    ],
    "ул. Ямальская": [
        "07:10", "07:46", "08:20", "08:57", "12:02", "12:36",
        "13:12", "15:52", "16:28", "17:12", "17:52", "18:32", "19:12",
    ],
    "ГСК Сфера": [
        "07:12", "07:48", "08:22", "08:59", "12:04", "12:38",
        "13:14", "15:54", "16:30", "17:14", "17:54", "18:34", "19:14",
    ],
    "2-й микрорайон": [
        "07:13", "07:49", "08:23", "09:00", "12:05", "12:39",
        "13:15", "15:55", "16:31", "17:15", "17:55", "18:35", "19:15",
    ],
    "Торговый город": [
        "07:15", "07:51", "08:25", "09:02", "12:07", "12:41",
        "13:17", "15:57", "16:33", "17:17", "17:57", "18:37", "19:17",
    ],
    "ГИБДД": [
        "07:16", "07:52", "08:26", "09:03", "12:08", "12:42",
        "13:20", "16:00", "16:36", "17:20", "18:00", "18:40", "19:20",
    ],
    "14-й микрорайон": [
        "07:18", "07:54", "08:28", "09:05", "12:10", "12:45",
        "13:22", "16:02", "16:38", "17:22", "18:02", "18:42", "19:22",
    ],
    "ул. Газовиков": [
        "07:19", "07:55", "08:29", "09:06", "12:11", "12:45",
        "13:23", "16:03", "16:39", "17:23", "18:03", "18:43", "19:23",
    ],
    "18-й микрорайон": [
        "07:22", "07:58", "08:32", "09:09", "12:14", "12:48",
        "13:26", "16:06", "16:42", "17:26", "18:06", "18:46", "19:26",
    ],
    "17-й микрорайон": [
        "07:24", "08:00", "08:34", "09:11", "12:16", "12:50",
        "13:28", "16:08", "16:44", "17:28", "18:08", "18:48", "19:28",
    ],
    "СОК «Ямал»": [
        "07:26", "08:02", "08:36", "09:13", "12:18", "12:52",
        "13:30", "16:10", "16:46", "17:30", "18:10", "18:50", "19:30",
    ],
    "12 микрорайон": [
        "07:28", "08:04", "08:38", "09:15", "12:20", "12:54",
        "13:32", "16:12", "16:48", "17:32", "18:12", "18:52", "19:32",
    ],
    "ТЦ «Меркурий»": [
        "07:30", "08:06", "08:40", "09:17", "12:22", "12:56",
        "13:34", "16:14", "16:50", "17:34", "18:14", "18:54", "19:34",
    ],
    "Городская больница": [
        "07:32", "08:08", "08:42", "09:19", "12:24", "12:58",
        "13:36", "16:16", "16:52", "17:36", "18:16", "18:56", "19:36",
    ],
    "Бородинский бульвар": [
        "07:33", "08:09", "08:43", "09:20", "12:25", "12:59",
        "13:37", "16:17", "16:53", "17:37", "18:17", "18:57", "19:37",
    ],
    "Школа №4": [
        "07:36", "08:12", "08:46", "09:23", "12:28", "13:02",
        "13:40", "16:20", "16:56", "17:40", "18:20", "19:00", "19:40",
    ],
    "Школа искусств": [
        "07:38", "08:14", "08:48", "09:25", "12:30", "13:04",
        "13:42", "16:22", "16:58", "17:42", "18:22", "19:02", "19:42",
    ],
    "ТЦ «Русь» (окончание движения)": [
        "07:40", "08:16", "08:50", "09:27", "12:32", "13:06",
        "13:44", "16:24", "17:00", "17:44", "18:24", "19:04", "19:44",
    ],
}

# Manually transcribed schedule for route 2.  This is a longer loop
# beginning at the «Школа искусств» and ending at «Школа №4».  The bus
# operates fourteen departures per day on weekdays.  The times below
# were extracted from the provided timetable image.  Some stops appear
# twice on the route (for example «13-й микрорайон») – each occurrence
# is given its own entry.
ROUTE_2_SCHEDULE: dict[str, list[str]] = {
    "Школа искусств (начало движения)": [
        "06:39", "07:32", "08:17", "10:18", "12:25", "13:09",
        "13:53", "14:40", "15:25", "17:18", "18:05", "18:50", "19:35", "20:20",
    ],
    "Школа №4": [
        "06:40", "07:33", "08:18", "10:19", "12:26", "13:10",
        "13:54", "14:41", "15:26", "17:19", "18:06", "18:51", "19:36", "20:21",
    ],
    "СШ «Арктика»": [
        "06:42", "07:35", "08:20", "10:21", "12:28", "13:12",
        "13:56", "14:43", "15:28", "17:21", "18:08", "18:53", "19:38", "20:23",
    ],
    "ТЦ «Магнат»": [
        "06:44", "07:37", "08:22", "10:23", "12:30", "13:14",
        "13:58", "14:45", "15:30", "17:23", "18:10", "18:55", "19:40", "20:25",
    ],
    "2-й микрорайон": [
        "06:47", "07:40", "08:25", "10:26", "12:33", "13:17",
        "14:01", "14:48", "15:33", "17:26", "18:13", "18:58", "19:43", "20:28",
    ],
    "Пр-т Губкина": [
        "06:49", "07:42", "08:27", "10:28", "12:35", "13:19",
        "14:03", "14:50", "15:35", "17:28", "18:15", "19:00", "19:45", "20:30",
    ],
    "13-й микрорайон": [
        "06:52", "07:45", "08:30", "10:31", "12:38", "13:22",
        "14:06", "14:53", "15:38", "17:31", "18:18", "19:03", "19:48", "20:33",
    ],
    "15-й микрорайон": [
        "06:55", "07:47", "08:32", "10:34", "12:41", "13:25",
        "14:09", "14:56", "15:41", "17:34", "18:21", "19:06", "19:51", "20:36",
    ],
    "18-й микрорайон": [
        "06:57", "07:49", "08:35", "10:36", "12:43", "13:27",
        "14:11", "14:58", "15:42", "17:35", "18:22", "19:07", "19:52", "20:37",
    ],
    "17-й микрорайон": [
        "06:58", "07:51", "08:36", "10:37", "12:44", "13:28",
        "14:12", "14:59", "15:43", "17:37", "18:24", "19:09", "19:54", "20:39",
    ],
    "СОК «Ямал»": [
        "07:00", "07:53", "08:38", "10:39", "12:46", "13:30",
        "14:14", "15:01", "15:46", "17:39", "18:26", "19:11", "19:56", "20:41",
    ],
    "Школа №7": [
        "07:02", "07:55", "08:40", "10:41", "12:48", "13:32",
        "14:16", "15:03", "15:48", "17:41", "18:28", "19:13", "19:58", "20:43",
    ],
    "13-й микрорайон (второй)": [
        "07:05", "07:58", "08:41", "10:43", "12:50", "13:34",
        "14:18", "15:05", "15:50", "17:43", "18:29", "19:14", "19:59", "20:44",
    ],
    "Лицей": [
        "07:09", "08:00", "08:44", "10:46", "12:53", "13:37",
        "14:21", "15:08", "15:53", "17:46", "18:33", "19:18", "20:03", "20:48",
    ],
    "Торговый город (возврат)": [
        "07:08", "08:01", "08:45", "10:47", "12:54", "13:38",
        "14:22", "15:09", "15:54", "17:47", "18:34", "19:19", "20:04", "20:49",
    ],
    "2-й микрорайон (возврат)": [
        "07:11", "08:05", "08:48", "10:49", "12:56", "13:40",
        "14:24", "15:11", "15:56", "17:49", "18:36", "19:21", "20:06", "20:51",
    ],
    "ул. Дружбы": [
        "07:12", "08:06", "08:50", "10:51", "12:58", "13:42",
        "14:26", "15:12", "15:58", "17:51", "18:38", "19:23", "20:08", "20:53",
    ],
    "ТЦ «Русь»": [
        "07:14", "08:10", "08:53", "10:55", "13:02", "13:46",
        "14:30", "15:16", "16:03", "17:53", "18:40", "19:25", "20:10", "20:55",
    ],
    "СШ «Арктика» (возврат)": [
        "07:17", "08:13", "08:55", "10:56", "13:03", "13:47",
        "14:32", "15:18", "16:05", "17:56", "18:43", "19:28", "20:13", "20:58",
    ],
    "Школа №4 (окончание движения)": [
        "07:18", "08:11", "08:56", "10:57", "13:04", "13:48",
        "14:33", "15:19", "16:04", "17:57", "18:44", "19:29", "20:14", "21:00",
    ],
}

# Note: Routes 3–7 are complex and include multiple variants (e.g.
# semi‑circular loops and by‑request stops).  Fully transcribing
# those schedules is beyond the scope of this example; if you need
# additional routes, follow the structure used above for routes 1 and 2,
# listing each stop and its departure times.

BUS_SCHEDULES: dict[str, dict[str, list[str]]] = {
    "route8": ROUTE_8_SCHEDULE,
    "route6": ROUTE_6_SCHEDULE,
    "route1": ROUTE_1_SCHEDULE,
    "route2": ROUTE_2_SCHEDULE,
    # Routes 3–7 can be added here when transcribed.
}

def find_stop_names() -> set[str]:
    """Return a set of all stop names across all routes."""
    stops: set[str] = set()
    for route_data in BUS_SCHEDULES.values():
        stops.update(route_data.keys())
    return stops


def get_departure_times_for_stop(stop_name: str) -> dict[str, list[str]]:
    """Return a mapping of route identifiers to departure times for a given stop.

    Parameters
    ----------
    stop_name : str
        Name of the bus stop (case–insensitive).  Leading/trailing spaces are
        ignored.

    Returns
    -------
    dict[str, list[str]]
        A dictionary where keys are route identifiers (e.g. ``route8``) and
        values are sorted lists of departure times (``HH:MM``) for that stop.
        If the stop is not found in any route, the returned dictionary is
        empty.
    """
    normalized = stop_name.strip().lower()
    result: dict[str, list[str]] = {}
    for route, stops in BUS_SCHEDULES.items():
        for stop, times in stops.items():
            if stop.lower() == normalized:
                # sort times lexicographically (which is correct for HH:MM)
                result[route] = sorted(times)
                break
    return result