# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2027-01-02T14:17:06+00:00): 27/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 419 | 5169 | 12 |  |
| `super-pharm` | `geo-blocked` | 308 | 6982 | 573 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 6105 | 103 |  |
| `carrefour` | `geo-blocked` | 147 | 10951 | 177 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 604 | 957 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5298 | 923 |  |
| `tiv-taam` | `ok` | 55 | 97 | 29 |  |
| `yochananof` | `ok` | 52 | 11755 | 1543 |  |
| `osher-ad` | `ok` | 24 | 5785 | 789 |  |
| `dor-alon` | `ok` | 158 | 1419 | 316 |  |
| `keshet-teamim` | `ok` | 28 | 4452 | 1904 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `ok` | 8 | 12155 | 545 |  |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 74 | 5356 | 461 |  |
| `salach-dabach` | `ok` | 12 | 12174 | 2057 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 86 | 3318 | 323 |  |
| `super-bareket` | `ok` | 15 | 4944 | 707 |  |
| `king-store` | `ok` | 48 | 2436 | 254 |  |
| `maayan-2000` | `ok` | 38 | 3370 | 473 |  |
| `meshnat-yosef` | `ok` | 4 | 5905 | 269 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3880 | 557 |  |
| `shuk-hayir` | `ok` | 26 | 1891 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4289 | 491 |  |
| `city-market` | `ok` | 72 | 3966 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9235 | 3798 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12264 | 4486 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 8880 | 2873 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
