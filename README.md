# Forex Market Hours & Trading Sessions Data (JSON)

Open-source reference data for global **Forex market hours**, major **trading session overlaps** (Sydney, Tokyo, London, New York), and **Daylight Saving Time (DST)** schedules in UTC.

> 🌐 **Live Tracker & Real-Time Alerts:** For live market open/close countdowns, interactive session clocks, and instant Telegram opening alerts, visit **[FXOpenHours.com](https://fxopenhours.com)**.

---

## Global Forex Trading Sessions (UTC)

The Forex market operates 24 hours a day, 5 days a week—from Sunday 21:00/22:00 UTC until Friday 21:00/22:00 UTC.

| Session | Local Timezone | Standard Time (UTC) | Daylight Saving Time (UTC) | Most Active Pairs |
| :--- | :--- | :--- | :--- | :--- |
| **Sydney** | Australia/Sydney | 21:00 – 06:00 | 22:00 – 07:00 | AUD/USD, NZD/USD, AUD/JPY |
| **Tokyo (Asian)** | Asia/Tokyo | 00:00 – 09:00 | *No DST observed* | USD/JPY, EUR/JPY, GBP/JPY |
| **London (European)** | Europe/London | 08:00 – 17:00 | 07:00 – 16:00 | EUR/USD, GBP/USD, EUR/GBP |
| **New York (US)** | America/New_York | 13:00 – 22:00 | 12:00 – 21:00 | EUR/USD, USD/CAD, XAU/USD |

---

## Peak Liquidity: Session Overlaps

The highest trading volume and tightest spreads typically occur when two major financial centers are open simultaneously:

* **London – New York Overlap (13:00 – 17:00 UTC Standard / 12:00 – 16:00 UTC DST):** The most liquid and volatile window of the trading day.
* **Tokyo – London Overlap (08:00 – 09:00 UTC Standard / 07:00 – 09:00 UTC DST):** Moderate volatility transition into the European open.

---

## How to Use `sessions.json`

You can fetch the raw JSON directly in your trading bots, dashboards, or scripts:

```text
[https://raw.githubusercontent.com/fxopenhours/forex-market-hours-data/main/sessions.json](https://raw.githubusercontent.com/fxopenhours/forex-market-hours-data/main/sessions.json)
