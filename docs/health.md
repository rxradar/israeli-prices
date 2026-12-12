# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-12T22:56:48+00:00): 24/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 417 | 6468 | 21 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 6126 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 11017 | 532 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5257 | 949 |  |
| `tiv-taam` | `ok` | 54 | 54 | 23 |  |
| `yochananof` | `ok` | 51 | 11766 | 1482 |  |
| `osher-ad` | `degraded` | 24 | — | — | prices: FileNotFound: osher-ad: no PriceFull file | promos: FileNotFound: osher-ad: no PromoFull file |
| `dor-alon` | `ok` | 157 | 1449 | 330 |  |
| `keshet-teamim` | `ok` | 28 | 19547 | 2860 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 12240 | 1256 |  |
| `stop-market` | `ok` | 11 | 14460 | 2766 |  |
| `fresh-market` | `ok` | 73 | 5663 | 826 |  |
| `salach-dabach` | `ok` | 12 | 12230 | 2078 |  |
| `super-yuda` | `ok` | 26 | 5528 | 421 |  |
| `yellow` | `ok` | 242 | 2668 | 786 |  |
| `good-pharm` | `ok` | 85 | 3263 | 320 |  |
| `super-bareket` | `ok` | 15 | 4980 | 693 |  |
| `king-store` | `ok` | 48 | 2377 | 244 |  |
| `maayan-2000` | `ok` | 38 | 3206 | 416 |  |
| `meshnat-yosef` | `ok` | 4 | 5701 | 252 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 4125 | 629 |  |
| `shuk-hayir` | `ok` | 26 | 1489 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4303 | 507 |  |
| `city-market` | `ok` | 73 | 2947 | 302 |  |
| `victory` | `down` | — | — | — | stores: FileNotFound: victory: no Stores file | prices: FileNotFound: victory: no PriceFull file | promos: FileNotFound: victory: no PromoFull file |
| `mahsanei-hashuk` | `down` | — | — | — | stores: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 attempts: The read operation timed out | prices: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 attempts: The read operation timed out | promos: PortalError: GET https://laibcatalog.c |
| `het-cohen` | `down` | — | — | — | stores: FileNotFound: het-cohen: no Stores file | prices: FileNotFound: het-cohen: no PriceFull file | promos: FileNotFound: het-cohen: no PromoFull file |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
