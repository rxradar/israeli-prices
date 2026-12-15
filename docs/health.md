# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-15T03:17:25+00:00): 24/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 416 | 6481 | 14 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 0 | 615 |  |
| `carrefour` | `geo-blocked` | 147 | 5616 | 1753 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5266 | 947 |  |
| `tiv-taam` | `ok` | 54 | 54 | 23 |  |
| `yochananof` | `ok` | 51 | 11754 | 1523 |  |
| `osher-ad` | `degraded` | 24 | — | — | prices: FileNotFound: osher-ad: no PriceFull file | promos: FileNotFound: osher-ad: no PromoFull file |
| `dor-alon` | `ok` | 157 | 1167 | 333 |  |
| `keshet-teamim` | `ok` | 28 | 4271 | 2873 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 13798 | 1259 |  |
| `stop-market` | `ok` | 11 | 10697 | 2761 |  |
| `fresh-market` | `ok` | 73 | 9209 | 1532 |  |
| `salach-dabach` | `ok` | 12 | 12218 | 2083 |  |
| `super-yuda` | `ok` | 26 | 6425 | 421 |  |
| `yellow` | `ok` | 242 | 815 | 775 |  |
| `good-pharm` | `ok` | 85 | 3076 | 0 |  |
| `super-bareket` | `ok` | 15 | 4932 | 693 |  |
| `king-store` | `ok` | 48 | 1991 | 244 |  |
| `maayan-2000` | `ok` | 38 | 3125 | 404 |  |
| `meshnat-yosef` | `ok` | 4 | 5669 | 260 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3865 | 579 |  |
| `shuk-hayir` | `ok` | 26 | 1472 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4302 | 494 |  |
| `city-market` | `ok` | 73 | 4098 | 0 |  |
| `victory` | `degraded` | — | 10078 | 4128 | stores: FileNotFound: victory: no Stores file |
| `mahsanei-hashuk` | `degraded` | — | 12488 | 6012 | stores: FileNotFound: mahsanei-hashuk: no Stores file |
| `het-cohen` | `down` | — | — | — | stores: FileNotFound: het-cohen: no Stores file | prices: FileNotFound: het-cohen: no PriceFull file | promos: FileNotFound: het-cohen: no PromoFull file |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
