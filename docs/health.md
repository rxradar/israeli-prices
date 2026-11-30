# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-11-30T19:59:52+00:00): 28/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6506 | 13 |  |
| `super-pharm` | `down` | — | — | — | stores: FileNotFound: super-pharm: no Stores file | prices: FileNotFound: super-pharm: no PriceFull file | promos: FileNotFound: super-pharm: no PromoFull file |
| `wolt` | `ok` | 37 | 0 | 675 |  |
| `carrefour` | `geo-blocked` | 147 | 11095 | 1699 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5311 | 1103 |  |
| `tiv-taam` | `ok` | 54 | 69 | 27 |  |
| `yochananof` | `ok` | 51 | 11840 | 1488 |  |
| `osher-ad` | `ok` | 24 | 5901 | 941 |  |
| `dor-alon` | `ok` | 157 | 1630 | 337 |  |
| `keshet-teamim` | `ok` | 28 | 12689 | 2395 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 13817 | 1227 |  |
| `stop-market` | `ok` | 11 | 17609 | 2384 |  |
| `fresh-market` | `ok` | 73 | 8302 | 797 |  |
| `salach-dabach` | `ok` | 12 | 12278 | 2092 |  |
| `super-yuda` | `ok` | 26 | 6478 | 409 |  |
| `yellow` | `ok` | 242 | 1652 | 766 |  |
| `good-pharm` | `ok` | 85 | 3316 | 352 |  |
| `super-bareket` | `ok` | 15 | 4909 | 741 |  |
| `king-store` | `ok` | 48 | 2306 | 267 |  |
| `maayan-2000` | `ok` | 38 | 2947 | 444 |  |
| `meshnat-yosef` | `ok` | 4 | 5602 | 280 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3874 | 538 |  |
| `shuk-hayir` | `ok` | 26 | 1855 | 0 |  |
| `super-sapir` | `ok` | 130 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4310 | 513 |  |
| `city-market` | `ok` | 73 | 4132 | 0 |  |
| `victory` | `geo-blocked` | 70 | 8206 | 3312 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 72 | 12486 | 4641 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 7246 | 3062 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
