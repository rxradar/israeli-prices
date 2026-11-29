# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-11-29T16:02:36+00:00): 28/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6498 | 23 |  |
| `super-pharm` | `down` | — | — | — | stores: FileNotFound: super-pharm: no Stores file | prices: FileNotFound: super-pharm: no PriceFull file | promos: FileNotFound: super-pharm: no PromoFull file |
| `wolt` | `ok` | 37 | 0 | 701 |  |
| `carrefour` | `geo-blocked` | 147 | 11097 | 1682 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 14055 | 2747 |  |
| `tiv-taam` | `ok` | 54 | 69 | 27 |  |
| `yochananof` | `ok` | 51 | 11829 | 1488 |  |
| `osher-ad` | `ok` | 24 | 5992 | 884 |  |
| `dor-alon` | `ok` | 157 | 1969 | 335 |  |
| `keshet-teamim` | `ok` | 28 | 16035 | 2595 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 10671 | 1229 |  |
| `stop-market` | `ok` | 11 | 14463 | 3859 |  |
| `fresh-market` | `ok` | 73 | 5677 | 915 |  |
| `salach-dabach` | `ok` | 12 | 12274 | 2084 |  |
| `super-yuda` | `ok` | 26 | 6480 | 329 |  |
| `yellow` | `ok` | 242 | 817 | 743 |  |
| `good-pharm` | `ok` | 85 | 3324 | 351 |  |
| `super-bareket` | `ok` | 15 | 4883 | 1017 |  |
| `king-store` | `ok` | 48 | 2306 | 269 |  |
| `maayan-2000` | `ok` | 38 | 2921 | 435 |  |
| `meshnat-yosef` | `ok` | 4 | 5606 | 275 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3898 | 542 |  |
| `shuk-hayir` | `ok` | 26 | 1687 | 0 |  |
| `super-sapir` | `ok` | 130 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4306 | 513 |  |
| `city-market` | `ok` | 73 | 4142 | 0 |  |
| `victory` | `geo-blocked` | 70 | 8202 | 2127 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 72 | 12478 | 4897 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 8964 | 3029 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
