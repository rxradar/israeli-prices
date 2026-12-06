# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-06T16:11:28+00:00): 30/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6459 | 14 |  |
| `super-pharm` | `geo-blocked` | 307 | 8510 | 763 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 5863 | 510 |  |
| `carrefour` | `geo-blocked` | 147 | 11058 | 1683 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 601 | 875 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5281 | 943 |  |
| `tiv-taam` | `ok` | 54 | 69 | 26 |  |
| `yochananof` | `ok` | 51 | 11836 | 1407 |  |
| `osher-ad` | `ok` | 24 | 5887 | 768 |  |
| `dor-alon` | `ok` | 157 | 3800 | 606 |  |
| `keshet-teamim` | `ok` | 28 | 6366 | 1628 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 12239 | 1276 |  |
| `stop-market` | `ok` | 11 | 17672 | 2851 |  |
| `fresh-market` | `ok` | 73 | 8289 | 791 |  |
| `salach-dabach` | `ok` | 12 | 12273 | 2036 |  |
| `super-yuda` | `ok` | 26 | 6460 | 0 |  |
| `yellow` | `ok` | 242 | 1666 | 744 |  |
| `good-pharm` | `ok` | 85 | 3256 | 280 |  |
| `super-bareket` | `ok` | 15 | 4874 | 694 |  |
| `king-store` | `ok` | 48 | 2333 | 230 |  |
| `maayan-2000` | `ok` | 38 | 2995 | 412 |  |
| `meshnat-yosef` | `ok` | 4 | 5678 | 260 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 4078 | 613 |  |
| `shuk-hayir` | `ok` | 26 | 1494 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4313 | 517 |  |
| `city-market` | `ok` | 73 | 4083 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9728 | 4014 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 72 | 12530 | 5776 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 10888 | 3022 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
