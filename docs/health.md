# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-13T22:40:05+00:00): 25/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 416 | 6468 | 21 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 6042 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 11008 | 1709 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5264 | 2545 |  |
| `tiv-taam` | `ok` | 54 | 54 | 23 |  |
| `yochananof` | `ok` | 51 | 11766 | 1482 |  |
| `osher-ad` | `ok` | 24 | 5829 | 766 |  |
| `dor-alon` | `ok` | 157 | 2093 | 330 |  |
| `keshet-teamim` | `ok` | 28 | 9723 | 2859 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 15041 | 1252 |  |
| `stop-market` | `ok` | 11 | 16019 | 2746 |  |
| `fresh-market` | `ok` | 73 | 7115 | 1566 |  |
| `salach-dabach` | `ok` | 12 | 12225 | 2072 |  |
| `super-yuda` | `ok` | 26 | 5623 | 421 |  |
| `yellow` | `ok` | 242 | 1805 | 773 |  |
| `good-pharm` | `ok` | 85 | 3231 | 317 |  |
| `super-bareket` | `ok` | 15 | 4911 | 670 |  |
| `king-store` | `ok` | 48 | 2366 | 240 |  |
| `maayan-2000` | `ok` | 38 | 3021 | 364 |  |
| `meshnat-yosef` | `ok` | 4 | 5669 | 233 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 4003 | 578 |  |
| `shuk-hayir` | `ok` | 26 | 1274 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4303 | 476 |  |
| `city-market` | `ok` | 73 | 4104 | 0 |  |
| `victory` | `down` | — | — | — | stores: FileNotFound: victory: no Stores file | prices: FileNotFound: victory: no PriceFull file | promos: FileNotFound: victory: no PromoFull file |
| `mahsanei-hashuk` | `down` | — | — | — | stores: FileNotFound: mahsanei-hashuk: no Stores file | prices: FileNotFound: mahsanei-hashuk: no PriceFull file | promos: FileNotFound: mahsanei-hashuk: no PromoFull file |
| `het-cohen` | `down` | — | — | — | stores: FileNotFound: het-cohen: no Stores file | prices: FileNotFound: het-cohen: no PriceFull file | promos: FileNotFound: het-cohen: no PromoFull file |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
