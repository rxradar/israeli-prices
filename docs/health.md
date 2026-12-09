# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-09T22:09:42+00:00): 21/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6455 | 21 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 0 | 656 |  |
| `carrefour` | `geo-blocked` | 147 | 11001 | 1723 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5241 | 2563 |  |
| `tiv-taam` | `degraded` | 54 | — | — | prices: FileNotFound: tiv-taam: no PriceFull file | promos: FileNotFound: tiv-taam: no PromoFull file |
| `yochananof` | `degraded` | 51 | 7527 | — | promos: FileNotFound: yochananof: no PromoFull file |
| `osher-ad` | `degraded` | 24 | — | — | prices: FileNotFound: osher-ad: no PriceFull file | promos: FileNotFound: osher-ad: no PromoFull file |
| `dor-alon` | `ok` | 157 | 6059 | 607 |  |
| `keshet-teamim` | `ok` | 28 | 20867 | 2884 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 15040 | 1322 |  |
| `stop-market` | `degraded` | 11 | 18710 | — | promos: FileNotFound: stop-market: no PromoFull file |
| `fresh-market` | `ok` | 73 | 7940 | 1065 |  |
| `salach-dabach` | `ok` | 12 | 17472 | 2071 |  |
| `super-yuda` | `ok` | 26 | 5603 | 421 |  |
| `yellow` | `ok` | 242 | 1901 | 745 |  |
| `good-pharm` | `ok` | 85 | 3231 | 311 |  |
| `super-bareket` | `ok` | 15 | 4880 | 720 |  |
| `king-store` | `ok` | 48 | 2346 | 228 |  |
| `maayan-2000` | `ok` | 38 | 3020 | 406 |  |
| `meshnat-yosef` | `ok` | 4 | 5658 | 253 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3938 | 628 |  |
| `shuk-hayir` | `ok` | 26 | 1417 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4304 | 513 |  |
| `city-market` | `ok` | 73 | 4107 | 0 |  |
| `victory` | `down` | — | — | — | stores: FileNotFound: victory: no Stores file | prices: FileNotFound: victory: no PriceFull file | promos: FileNotFound: victory: no PromoFull file |
| `mahsanei-hashuk` | `down` | — | — | — | stores: FileNotFound: mahsanei-hashuk: no Stores file | prices: FileNotFound: mahsanei-hashuk: no PriceFull file | promos: FileNotFound: mahsanei-hashuk: no PromoFull file |
| `het-cohen` | `down` | — | — | — | stores: FileNotFound: het-cohen: no Stores file | prices: FileNotFound: het-cohen: no PriceFull file | promos: FileNotFound: het-cohen: no PromoFull file |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
