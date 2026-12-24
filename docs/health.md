# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-24T14:41:22+00:00): 23/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 419 | 6464 | 15 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 6290 | 723 |  |
| `carrefour` | `geo-blocked` | 147 | 10956 | 1844 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `degraded` | — | 5289 | 952 | stores: FileNotFound: rami-levy: no Stores file |
| `tiv-taam` | `ok` | 54 | 80 | 31 |  |
| `yochananof` | `ok` | 52 | 11721 | 1524 |  |
| `osher-ad` | `degraded` | — | 5807 | 827 | stores: FileNotFound: osher-ad: no Stores file |
| `dor-alon` | `ok` | 158 | 1516 | 330 |  |
| `keshet-teamim` | `ok` | 28 | 4326 | 1901 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `ok` | 8 | 12146 | 1266 |  |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 73 | 9218 | 1549 |  |
| `salach-dabach` | `ok` | 12 | 12191 | 2089 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 85 | 3244 | 342 |  |
| `super-bareket` | `ok` | 15 | 4933 | 710 |  |
| `king-store` | `ok` | 48 | 2407 | 251 |  |
| `maayan-2000` | `ok` | 38 | 3083 | 416 |  |
| `meshnat-yosef` | `ok` | 4 | 5627 | 259 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3522 | 528 |  |
| `shuk-hayir` | `ok` | 26 | 1517 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4291 | 475 |  |
| `city-market` | `ok` | 73 | 4045 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9433 | 3867 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12338 | 5931 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 7288 | 2402 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
