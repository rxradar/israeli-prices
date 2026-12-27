# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-27T14:16:15+00:00): 23/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 419 | 914 | 14 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 6071 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 10969 | 1791 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `degraded` | — | 5289 | 963 | stores: FileNotFound: rami-levy: no Stores file |
| `tiv-taam` | `ok` | 55 | 80 | 31 |  |
| `yochananof` | `ok` | 52 | 11700 | 1534 |  |
| `osher-ad` | `degraded` | — | 5802 | 828 | stores: ParseError: not valid XML: no element found: line 1, column 0 |
| `dor-alon` | `ok` | 158 | 1560 | 329 |  |
| `keshet-teamim` | `ok` | 28 | 13724 | 2898 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `ok` | 8 | 12140 | 1268 |  |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 73 | 8264 | 868 |  |
| `salach-dabach` | `ok` | 12 | 12211 | 2071 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 85 | 3259 | 343 |  |
| `super-bareket` | `ok` | 15 | 4949 | 711 |  |
| `king-store` | `ok` | 48 | 2392 | 252 |  |
| `maayan-2000` | `ok` | 38 | 3029 | 424 |  |
| `meshnat-yosef` | `ok` | 4 | 5612 | 256 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3701 | 536 |  |
| `shuk-hayir` | `ok` | 26 | 1629 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4300 | 478 |  |
| `city-market` | `ok` | 73 | 4042 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9374 | 4039 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12299 | 5933 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 10810 | 3109 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
