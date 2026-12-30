# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-30T14:54:48+00:00): 27/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 419 | 5137 | 18 |  |
| `super-pharm` | `geo-blocked` | 307 | 7329 | 838 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 0 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 10968 | 1777 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 606 | 974 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5282 | 967 |  |
| `tiv-taam` | `ok` | 55 | 98 | 32 |  |
| `yochananof` | `ok` | 52 | 11721 | 1567 |  |
| `osher-ad` | `ok` | 24 | 5804 | 831 |  |
| `dor-alon` | `ok` | 158 | 5205 | 688 |  |
| `keshet-teamim` | `ok` | 28 | 4390 | 1900 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `ok` | 8 | 14802 | 1271 |  |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 73 | 8263 | 878 |  |
| `salach-dabach` | `ok` | 12 | 12192 | 2079 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 86 | 3285 | 376 |  |
| `super-bareket` | `ok` | 15 | 4942 | 920 |  |
| `king-store` | `ok` | 48 | 2391 | 252 |  |
| `maayan-2000` | `ok` | 38 | 3125 | 445 |  |
| `meshnat-yosef` | `ok` | 4 | 5880 | 259 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3639 | 537 |  |
| `shuk-hayir` | `ok` | 26 | 1749 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4284 | 475 |  |
| `city-market` | `ok` | 73 | 3066 | 302 |  |
| `victory` | `geo-blocked` | 70 | 9280 | 3806 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12263 | 6026 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 10798 | 3088 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
