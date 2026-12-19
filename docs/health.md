# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-19T12:58:43+00:00): 21/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 417 | 6475 | 14 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 0 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 10983 | 1866 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 5292 | 948 |  |
| `tiv-taam` | `degraded` | 54 | — | — | prices: ParseError: not valid XML: not well-formed (invalid token): line 1, column 8 | promos: ParseError: not valid XML: syntax error: line 1, column 0 |
| `yochananof` | `down` | — | — | — | stores: ParseError: not valid XML: not well-formed (invalid token): line 1, column 8 | prices: ParseError: not valid XML: not well-formed (invalid token): line 1, column 9 | promos: ParseError: not valid XML: not well-formed (invalid token): line 1, column 8 |
| `osher-ad` | `ok` | 24 | 5807 | 806 |  |
| `dor-alon` | `down` | — | — | — | stores: ParseError: not valid XML: not well-formed (invalid token): line 1, column 9 | prices: ParseError: not valid XML: not well-formed (invalid token): line 1, column 8 | promos: ParseError: not valid XML: not well-formed (invalid token): line 1, column 8 |
| `keshet-teamim` | `ok` | 28 | 4310 | 1892 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `degraded` | 8 | — | — | prices: ParseError: not valid XML: not well-formed (invalid token): line 1, column 10 | promos: ParseError: not valid XML: not well-formed (invalid token): line 1, column 9 |
| `stop-market` | `degraded` | 11 | — | — | prices: ParseError: not valid XML: not well-formed (invalid token): line 1, column 10 | promos: ParseError: not valid XML: syntax error: line 1, column 0 |
| `fresh-market` | `ok` | 73 | 8298 | 857 |  |
| `salach-dabach` | `degraded` | 12 | — | — | prices: ParseError: not valid XML: not well-formed (invalid token): line 1, column 8 | promos: ParseError: not valid XML: syntax error: line 1, column 0 |
| `super-yuda` | `ok` | 26 | 31523 | 0 |  |
| `yellow` | `degraded` | 242 | — | — | prices: ParseError: not valid XML: not well-formed (invalid token): line 1, column 8 | promos: ParseError: not valid XML: syntax error: line 1, column 0 |
| `good-pharm` | `ok` | 85 | 3267 | 330 |  |
| `super-bareket` | `ok` | 15 | 4967 | 696 |  |
| `king-store` | `ok` | 48 | 2385 | 251 |  |
| `maayan-2000` | `ok` | 38 | 3361 | 430 |  |
| `meshnat-yosef` | `ok` | 4 | 5700 | 257 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3982 | 557 |  |
| `shuk-hayir` | `ok` | 26 | 1940 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4328 | 471 |  |
| `city-market` | `ok` | 73 | 2983 | 305 |  |
| `victory` | `geo-blocked` | 70 | 8809 | 4116 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12366 | 5862 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 7255 | 2366 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
