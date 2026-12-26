# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-26T13:59:03+00:00): 23/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 419 | 6458 | 14 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 6142 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 10973 | 1787 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `degraded` | — | 5288 | 952 | stores: FileNotFound: rami-levy: no Stores file |
| `tiv-taam` | `ok` | 55 | 80 | 31 |  |
| `yochananof` | `ok` | 52 | 11700 | 1532 |  |
| `osher-ad` | `degraded` | — | 5808 | 827 | stores: FileNotFound: osher-ad: no Stores file |
| `dor-alon` | `ok` | 158 | 3149 | 356 |  |
| `keshet-teamim` | `ok` | 28 | 4360 | 1902 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `ok` | 8 | 10571 | 1268 |  |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 73 | 8278 | 868 |  |
| `salach-dabach` | `ok` | 12 | 12217 | 2086 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 85 | 3280 | 345 |  |
| `super-bareket` | `ok` | 15 | 5005 | 716 |  |
| `king-store` | `ok` | 48 | 2374 | 255 |  |
| `maayan-2000` | `ok` | 38 | 3272 | 445 |  |
| `meshnat-yosef` | `ok` | 4 | 5640 | 256 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3843 | 553 |  |
| `shuk-hayir` | `ok` | 26 | 1854 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4312 | 477 |  |
| `city-market` | `ok` | 73 | 4013 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9374 | 3841 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12299 | 5932 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 7277 | 2390 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
