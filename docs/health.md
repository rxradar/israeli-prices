# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-29T15:39:10+00:00): 25/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 419 | 5131 | 18 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 474 | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 474 | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 474 |
| `wolt` | `ok` | 37 | 0 | 722 |  |
| `carrefour` | `geo-blocked` | 147 | 10960 | 1806 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 603 | 969 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5286 | 985 |  |
| `tiv-taam` | `ok` | 55 | 98 | 32 |  |
| `yochananof` | `ok` | 52 | 11717 | 1588 |  |
| `osher-ad` | `degraded` | — | 5803 | 825 | stores: ParseError: not valid XML: no element found: line 1, column 0 |
| `dor-alon` | `ok` | 158 | 4765 | 689 |  |
| `keshet-teamim` | `ok` | 28 | 4371 | 1900 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `ok` | 8 | 13747 | 1269 |  |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 73 | 8255 | 868 |  |
| `salach-dabach` | `ok` | 12 | 12193 | 2079 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 86 | 3288 | 372 |  |
| `super-bareket` | `ok` | 15 | 4910 | 709 |  |
| `king-store` | `ok` | 48 | 2391 | 254 |  |
| `maayan-2000` | `ok` | 38 | 3123 | 440 |  |
| `meshnat-yosef` | `ok` | 4 | 5582 | 255 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3718 | 561 |  |
| `shuk-hayir` | `ok` | 26 | 1780 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4290 | 496 |  |
| `city-market` | `ok` | 73 | 4026 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9318 | 3894 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12279 | 5976 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 10796 | 3137 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
