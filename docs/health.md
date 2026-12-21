# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-21T16:41:41+00:00): 22/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 417 | 6465 | 15 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 0 | 529 |  |
| `carrefour` | `geo-blocked` | 147 | 10979 | 1895 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `degraded` | — | 5305 | 950 | stores: FileNotFound: rami-levy: no Stores file |
| `tiv-taam` | `ok` | 54 | 54 | 23 |  |
| `yochananof` | `ok` | 52 | 11750 | 1487 |  |
| `osher-ad` | `degraded` | — | 5824 | 812 | stores: FileNotFound: osher-ad: no Stores file |
| `dor-alon` | `ok` | 157 | 3794 | 688 |  |
| `keshet-teamim` | `ok` | 28 | 4307 | 1891 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `down` | — | — | — | stores: FileNotFound: politzer: no Stores file | prices: FileNotFound: politzer: no PriceFull file | promos: FileNotFound: politzer: no PromoFull file |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 73 | 13754 | 1068 |  |
| `salach-dabach` | `ok` | 12 | 17355 | 2063 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 85 | 3221 | 332 |  |
| `super-bareket` | `ok` | 15 | 4926 | 702 |  |
| `king-store` | `ok` | 48 | 2408 | 247 |  |
| `maayan-2000` | `ok` | 38 | 3171 | 417 |  |
| `meshnat-yosef` | `ok` | 4 | 5677 | 254 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3885 | 534 |  |
| `shuk-hayir` | `ok` | 26 | 1732 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4306 | 472 |  |
| `city-market` | `ok` | 73 | 4060 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9158 | 3865 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12363 | 5918 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 8929 | 3110 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
