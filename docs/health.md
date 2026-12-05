# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-05T16:09:16+00:00): 30/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6459 | 14 |  |
| `super-pharm` | `geo-blocked` | 307 | 8582 | 754 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 0 | 512 |  |
| `carrefour` | `geo-blocked` | 147 | 11075 | 1689 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 600 | 863 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5296 | 1110 |  |
| `tiv-taam` | `ok` | 54 | 69 | 26 |  |
| `yochananof` | `ok` | 51 | 11836 | 1615 |  |
| `osher-ad` | `ok` | 24 | 5895 | 926 |  |
| `dor-alon` | `ok` | 157 | 1793 | 332 |  |
| `keshet-teamim` | `ok` | 28 | 6408 | 1628 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 15112 | 1262 |  |
| `stop-market` | `ok` | 11 | 17644 | 2872 |  |
| `fresh-market` | `ok` | 73 | 8300 | 800 |  |
| `salach-dabach` | `ok` | 12 | 12271 | 2051 |  |
| `super-yuda` | `ok` | 26 | 4867 | 413 |  |
| `yellow` | `ok` | 242 | 829 | 780 |  |
| `good-pharm` | `ok` | 85 | 3289 | 260 |  |
| `super-bareket` | `ok` | 15 | 4944 | 698 |  |
| `king-store` | `ok` | 48 | 2319 | 228 |  |
| `maayan-2000` | `ok` | 38 | 3216 | 425 |  |
| `meshnat-yosef` | `ok` | 4 | 5674 | 252 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 4169 | 643 |  |
| `shuk-hayir` | `ok` | 26 | 1826 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4320 | 517 |  |
| `city-market` | `ok` | 73 | 4035 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9864 | 3678 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 72 | 12530 | 5174 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 7282 | 2664 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
