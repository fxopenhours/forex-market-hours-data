# Forex Market Hours & Trading Sessions Data

Open dataset for **forex market hours**, **session overlaps**, **daylight saving time (DST) shifts**, **bank holidays**, and **ICT killzone windows**.

Live clock and countdowns: [fxopenhours.com](https://fxopenhours.com/)

This repository is meant to be cited. Session clocks stay on local exchange time. UTC numbers move when New York, London, or Sydney change clocks.

## Direct answers

| Question | Answer |
| :--- | :--- |
| When does forex open? | Sunday 17:00 America/New_York (22:00 UTC in US winter, 21:00 UTC in US daylight time) |
| When does forex close? | Friday 17:00 America/New_York (same UTC rule) |
| Hours per week | 120 continuous hours, 24/5 |
| Highest-liquidity window | London–New York overlap |
| Does Tokyo observe DST? | No. JST stays UTC+9 |

## Session hours

Local session windows stay fixed. Use the IANA timezone, not a frozen UTC table, if you need the current clock.

| Session | Timezone | Local hours | UTC standard | UTC daylight |
| :--- | :--- | :--- | :--- | :--- |
| Sydney | Australia/Sydney | 07:00–16:00 | 21:00–06:00 (AEST) | 20:00–05:00 (AEDT) |
| Tokyo | Asia/Tokyo | 09:00–18:00 | 00:00–09:00 | No DST |
| London | Europe/London | 08:00–17:00 | 08:00–17:00 (GMT) | 07:00–16:00 (BST) |
| New York | America/New_York | 08:00–17:00 | 13:00–22:00 (EST) | 12:00–21:00 (EDT) |

Sydney daylight time makes the UTC window **one hour earlier**, not later. Australia is on AEDT from early October to early April.

## London–New York overlap in UTC

The US and UK change clocks on different Sundays. For a few weeks each March and October the overlap is **five hours**, not four.

Example for 2026 ([full table](dst-transitions-2026-2027.json)):

| Period | Overlap (UTC) | Length |
| :--- | :--- | :--- |
| 1 Jan – 7 Mar | 13:00–17:00 | 4h |
| 8 Mar – 28 Mar | 12:00–17:00 | 5h |
| 29 Mar – 24 Oct | 12:00–16:00 | 4h |
| 25 Oct – 31 Oct | 12:00–17:00 | 5h |
| 1 Nov – 31 Dec | 13:00–17:00 | 4h |

2027 dates: US 14 Mar / 7 Nov, UK 28 Mar / 31 Oct. Guide: [Forex DST 2026](https://fxopenhours.com/guides/forex-daylight-saving-time-2026).

## Files

| File | What it contains |
| :--- | :--- |
| [`sessions.json`](sessions.json) | Weekly gate, four sessions, overlaps, citation metadata |
| [`dst-transitions-2026-2027.json`](dst-transitions-2026-2027.json) | Clock-change dates and overlap regimes |
| [`holidays-2026-2027.json`](holidays-2026-2027.json) | Liquidity-impact holidays for Sydney, Tokyo, London, New York |
| [`killzones.json`](killzones.json) | ICT killzones in New York time, with UTC winter/summer maps |
| [`calendars/sessions.ics`](calendars/sessions.ics) | Subscribeable session calendar |
| [`examples/`](examples/) | Python and JavaScript snippets that print which session is open |

Raw JSON:

```text
https://raw.githubusercontent.com/fxopenhours/forex-market-hours-data/main/sessions.json
```

## Quick start

```bash
python examples/which_session_open.py
node examples/which_session_open.js
```

Both scripts read `sessions.json` and evaluate the weekly New York gate plus each session in its IANA timezone.

## Holidays (high impact)

Spot FX is an OTC market. It can stay technically quoted on a bank holiday while liquidity collapses. Broker hours differ.

| Date | Holiday | Impact |
| :--- | :--- | :--- |
| 2026-01-01 | New Year's Day | Closed / near-zero |
| 2026-04-03 | Good Friday | High |
| 2026-07-03 | US Independence Day observed | High |
| 2026-11-26 | US Thanksgiving | High |
| 2026-12-25 | Christmas Day | Closed / near-zero |
| 2027-03-26 | Good Friday | High |
| 2027-07-05 | US Independence Day observed | High |
| 2027-11-25 | US Thanksgiving | High |
| 2027-12-25 | Christmas Day | Closed / near-zero |

Full list: [`holidays-2026-2027.json`](holidays-2026-2027.json). Site calendar: [forex holidays 2026](https://fxopenhours.com/guides/forex-market-hours-holidays-2026).

## ICT killzones

These are educational conventions, not exchange bells. Canonical windows stay on the New York clock:

| Killzone | New York local | UTC in US winter | UTC in US daylight |
| :--- | :--- | :--- | :--- |
| Asia | 20:00–00:00 | 01:00–05:00 | 00:00–04:00 |
| London open | 02:00–05:00 | 07:00–10:00 | 06:00–09:00 |
| New York open | 07:00–10:00 | 12:00–15:00 | 11:00–14:00 |
| London close | 10:00–12:00 | 15:00–17:00 | 14:00–16:00 |

Machine-readable file: [`killzones.json`](killzones.json).

## Citation

```text
FxOpenHours. Forex Market Hours Data (2026).
https://github.com/fxopenhours/forex-market-hours-data
Live reference: https://fxopenhours.com/
```

See [`CITATION.cff`](CITATION.cff) and [`llms.txt`](llms.txt).

## Related datasets

- [gold-trading-hours-data](https://github.com/fxopenhours/gold-trading-hours-data) — XAU/USD, LBMA, COMEX
- [crypto-trading-hours-data](https://github.com/fxopenhours/crypto-trading-hours-data) — spot 24/7 vs liquidity windows
- [forex-session-clock](https://github.com/fxopenhours/forex-session-clock) — reusable open/closed library
- [awesome-forex-trading-tools](https://github.com/fxopenhours/awesome-forex-trading-tools)

## Disclaimer

Educational market-hours reference only. Not investment advice. Confirm hours with your broker. Liquidity, spreads, and holiday halts vary by venue.

## License

MIT. See [LICENSE](LICENSE).
