# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-16T02:50:08+00:00): 24/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 416 | 6482 | 14 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 0 | 117 |  |
| `carrefour` | `geo-blocked` | 147 | 10987 | 1826 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5275 | 941 |  |
| `tiv-taam` | `ok` | 54 | 54 | 23 |  |
| `yochananof` | `ok` | 52 | 11739 | 1499 |  |
| `osher-ad` | `degraded` | 24 | — | — | prices: FileNotFound: osher-ad: no PriceFull file | promos: FileNotFound: osher-ad: no PromoFull file |
| `dor-alon` | `ok` | 157 | 1616 | 333 |  |
| `keshet-teamim` | `ok` | 28 | 20356 | 2905 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 13806 | 1259 |  |
| `stop-market` | `ok` | 11 | 17642 | 2752 |  |
| `fresh-market` | `ok` | 73 | 5684 | 865 |  |
| `salach-dabach` | `ok` | 12 | 12225 | 2087 |  |
| `super-yuda` | `ok` | 26 | 6416 | 423 |  |
| `yellow` | `ok` | 242 | 1194 | 749 |  |
| `good-pharm` | `ok` | 85 | 3224 | 323 |  |
| `super-bareket` | `ok` | 15 | 4922 | 690 |  |
| `king-store` | `ok` | 48 | 2377 | 242 |  |
| `maayan-2000` | `ok` | 38 | 3152 | 427 |  |
| `meshnat-yosef` | `ok` | 4 | 5654 | 256 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3865 | 579 |  |
| `shuk-hayir` | `ok` | 26 | 1472 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 3852 | 603 |  |
| `city-market` | `ok` | 73 | 4091 | 0 |  |
| `victory` | `down` | — | — | — | stores: FileNotFound: victory: no Stores file | prices: FileNotFound: victory: no PriceFull file | promos: FileNotFound: victory: no PromoFull file |
| `mahsanei-hashuk` | `degraded` | — | 9455 | 4411 | stores: FileNotFound: mahsanei-hashuk: no Stores file |
| `het-cohen` | `down` | — | — | — | stores: FileNotFound: het-cohen: no Stores file | prices: FileNotFound: het-cohen: no PriceFull file | promos: FileNotFound: het-cohen: no PromoFull file |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
