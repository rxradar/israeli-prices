# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-18T13:41:12+00:00): 28/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 417 | 6477 | 15 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 0 | 696 |  |
| `carrefour` | `geo-blocked` | 147 | 10989 | 1873 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5292 | 948 |  |
| `tiv-taam` | `ok` | 54 | 54 | 23 |  |
| `yochananof` | `ok` | 52 | 11776 | 1506 |  |
| `osher-ad` | `ok` | 24 | 5807 | 806 |  |
| `dor-alon` | `ok` | 157 | 4582 | 687 |  |
| `keshet-teamim` | `ok` | 28 | 6584 | 82 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 13776 | 1266 |  |
| `stop-market` | `ok` | 11 | 17600 | 2752 |  |
| `fresh-market` | `ok` | 73 | 9215 | 1537 |  |
| `salach-dabach` | `ok` | 12 | 12202 | 2087 |  |
| `super-yuda` | `ok` | 26 | 6418 | 424 |  |
| `yellow` | `ok` | 242 | 1652 | 737 |  |
| `good-pharm` | `ok` | 85 | 3232 | 330 |  |
| `super-bareket` | `ok` | 15 | 4895 | 694 |  |
| `king-store` | `ok` | 48 | 2396 | 250 |  |
| `maayan-2000` | `ok` | 38 | 3194 | 416 |  |
| `meshnat-yosef` | `ok` | 4 | 5682 | 257 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3853 | 551 |  |
| `shuk-hayir` | `ok` | 26 | 1844 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4313 | 479 |  |
| `city-market` | `ok` | 73 | 2907 | 299 |  |
| `victory` | `geo-blocked` | 70 | 9526 | 4103 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12384 | 5943 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 10844 | 3134 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
