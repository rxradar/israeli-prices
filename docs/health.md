# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-08T19:21:51+00:00): 29/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6465 | 21 |  |
| `super-pharm` | `geo-blocked` | 307 | 7485 | 582 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 5229 | 650 |  |
| `carrefour` | `geo-blocked` | 147 | 11063 | 1736 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5271 | 980 |  |
| `tiv-taam` | `ok` | 54 | 69 | 26 |  |
| `yochananof` | `ok` | 51 | 11807 | 1539 |  |
| `osher-ad` | `ok` | 24 | 5864 | 868 |  |
| `dor-alon` | `ok` | 157 | 5713 | 621 |  |
| `keshet-teamim` | `ok` | 28 | 20733 | 2852 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 13847 | 1275 |  |
| `stop-market` | `ok` | 11 | 8508 | 2847 |  |
| `fresh-market` | `ok` | 73 | 8284 | 809 |  |
| `salach-dabach` | `ok` | 12 | 12260 | 2072 |  |
| `super-yuda` | `ok` | 26 | 6458 | 419 |  |
| `yellow` | `ok` | 242 | 2116 | 747 |  |
| `good-pharm` | `ok` | 85 | 3255 | 312 |  |
| `super-bareket` | `ok` | 15 | 4876 | 699 |  |
| `king-store` | `ok` | 48 | 2343 | 227 |  |
| `maayan-2000` | `ok` | 38 | 2935 | 404 |  |
| `meshnat-yosef` | `ok` | 4 | 5655 | 260 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 4056 | 634 |  |
| `shuk-hayir` | `ok` | 26 | 1447 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4309 | 534 |  |
| `city-market` | `ok` | 73 | 4086 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9825 | 3764 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 72 | 11384 | 4962 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 10885 | 3060 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
