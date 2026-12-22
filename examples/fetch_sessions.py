#!/usr/bin/env python3
"""Fetch the public sessions.json dataset and print session names."""

from __future__ import annotations

import json
import urllib.request

URL = "https://raw.githubusercontent.com/fxopenhours/forex-market-hours-data/main/sessions.json"


def main() -> None:
    with urllib.request.urlopen(URL, timeout=20) as response:
        payload = json.loads(response.read().decode("utf-8"))
    print(payload["name"])
    print(payload["marketWeek"]["rule"])
    for session in payload["sessions"]:
        print(f"- {session['name']}: {session['localOpen']}-{session['localClose']} {session['ianaTimezone']}")


if __name__ == "__main__":
    main()
