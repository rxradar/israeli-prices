# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-31T15:06:43+00:00): 27/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 419 | 5143 | 18 |  |
| `super-pharm` | `geo-blocked` | 307 | 7380 | 554 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 6130 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 10952 | 1737 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 607 | 972 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5297 | 969 |  |
| `tiv-taam` | `ok` | 55 | 98 | 32 |  |
| `yochananof` | `ok` | 52 | 11743 | 1566 |  |
| `osher-ad` | `ok` | 24 | 5787 | 829 |  |
| `dor-alon` | `ok` | 158 | 1614 | 331 |  |
| `keshet-teamim` | `ok` | 28 | 4410 | 1900 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `ok` | 8 | 13771 | 1271 |  |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 74 | 8282 | 879 |  |
| `salach-dabach` | `ok` | 12 | 12177 | 2077 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 86 | 3278 | 377 |  |
| `super-bareket` | `ok` | 15 | 4898 | 703 |  |
| `king-store` | `ok` | 48 | 2410 | 251 |  |
| `maayan-2000` | `ok` | 38 | 3103 | 432 |  |
| `meshnat-yosef` | `ok` | 4 | 5863 | 261 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3476 | 522 |  |
| `shuk-hayir` | `ok` | 26 | 1594 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4294 | 476 |  |
| `city-market` | `ok` | 73 | 3060 | 301 |  |
| `victory` | `geo-blocked` | 70 | 9907 | 4290 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12300 | 5973 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 7275 | 2749 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
