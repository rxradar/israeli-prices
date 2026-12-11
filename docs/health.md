# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-10T23:47:40+00:00): 24/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6459 | 21 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 6152 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 10989 | 1721 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5245 | 959 |  |
| `tiv-taam` | `ok` | 54 | 69 | 27 |  |
| `yochananof` | `ok` | 51 | 11767 | 1555 |  |
| `osher-ad` | `degraded` | 24 | — | — | prices: FileNotFound: osher-ad: no PriceFull file | promos: FileNotFound: osher-ad: no PromoFull file |
| `dor-alon` | `ok` | 157 | 1823 | 331 |  |
| `keshet-teamim` | `ok` | 28 | 16430 | 2876 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 14492 | 1319 |  |
| `stop-market` | `ok` | 11 | 10701 | 2849 |  |
| `fresh-market` | `ok` | 73 | 7096 | 1572 |  |
| `salach-dabach` | `ok` | 12 | 12227 | 2087 |  |
| `super-yuda` | `ok` | 26 | 6422 | 421 |  |
| `yellow` | `ok` | 242 | 1215 | 745 |  |
| `good-pharm` | `ok` | 85 | 3231 | 314 |  |
| `super-bareket` | `ok` | 15 | 4888 | 726 |  |
| `king-store` | `ok` | 48 | 2345 | 233 |  |
| `maayan-2000` | `ok` | 38 | 2965 | 414 |  |
| `meshnat-yosef` | `ok` | 4 | 5641 | 260 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3728 | 597 |  |
| `shuk-hayir` | `ok` | 26 | 1355 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4290 | 515 |  |
| `city-market` | `ok` | 73 | 2986 | 299 |  |
| `victory` | `down` | — | — | — | stores: FileNotFound: victory: no Stores file | prices: FileNotFound: victory: no PriceFull file | promos: FileNotFound: victory: no PromoFull file |
| `mahsanei-hashuk` | `down` | — | — | — | stores: FileNotFound: mahsanei-hashuk: no Stores file | prices: FileNotFound: mahsanei-hashuk: no PriceFull file | promos: FileNotFound: mahsanei-hashuk: no PromoFull file |
| `het-cohen` | `down` | — | — | — | stores: FileNotFound: het-cohen: no Stores file | prices: FileNotFound: het-cohen: no PriceFull file | promos: FileNotFound: het-cohen: no PromoFull file |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
