# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-23T14:41:17+00:00): 23/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 419 | 6467 | 15 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 6109 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 10975 | 1799 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `degraded` | — | 5281 | 950 | stores: FileNotFound: rami-levy: no Stores file |
| `tiv-taam` | `ok` | 54 | 80 | 31 |  |
| `yochananof` | `ok` | 52 | 11755 | 1518 |  |
| `osher-ad` | `degraded` | — | 5811 | 823 | stores: FileNotFound: osher-ad: no Stores file |
| `dor-alon` | `ok` | 158 | 6075 | 688 |  |
| `keshet-teamim` | `ok` | 28 | 4326 | 1899 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `ok` | 8 | 14512 | 1269 |  |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 73 | 9223 | 1542 |  |
| `salach-dabach` | `ok` | 12 | 12194 | 2081 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 85 | 3238 | 340 |  |
| `super-bareket` | `ok` | 15 | 4924 | 715 |  |
| `king-store` | `ok` | 48 | 2416 | 252 |  |
| `maayan-2000` | `ok` | 38 | 3110 | 439 |  |
| `meshnat-yosef` | `ok` | 4 | 5670 | 256 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3627 | 536 |  |
| `shuk-hayir` | `ok` | 26 | 1633 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4297 | 474 |  |
| `city-market` | `ok` | 73 | 4055 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9469 | 3876 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12355 | 6007 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 10830 | 3116 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
