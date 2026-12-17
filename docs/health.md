# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-17T14:00:19+00:00): 28/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 417 | 6482 | 15 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 6120 | 690 |  |
| `carrefour` | `geo-blocked` | 147 | 10996 | 1847 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5293 | 947 |  |
| `tiv-taam` | `ok` | 54 | 54 | 23 |  |
| `yochananof` | `ok` | 52 | 11787 | 1508 |  |
| `osher-ad` | `ok` | 24 | 5805 | 807 |  |
| `dor-alon` | `ok` | 157 | 5326 | 688 |  |
| `keshet-teamim` | `ok` | 28 | 19528 | 2879 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 13822 | 1264 |  |
| `stop-market` | `ok` | 11 | 18367 | 2752 |  |
| `fresh-market` | `ok` | 73 | 9211 | 1534 |  |
| `salach-dabach` | `ok` | 12 | 12217 | 2089 |  |
| `super-yuda` | `ok` | 26 | 6420 | 423 |  |
| `yellow` | `ok` | 242 | 1800 | 736 |  |
| `good-pharm` | `ok` | 85 | 3212 | 324 |  |
| `super-bareket` | `ok` | 15 | 4864 | 692 |  |
| `king-store` | `ok` | 48 | 2382 | 245 |  |
| `maayan-2000` | `ok` | 38 | 3125 | 419 |  |
| `meshnat-yosef` | `ok` | 4 | 5652 | 258 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3673 | 540 |  |
| `shuk-hayir` | `ok` | 26 | 1562 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4315 | 480 |  |
| `city-market` | `ok` | 73 | 4095 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9544 | 4102 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 9863 | 4512 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 10841 | 3102 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
