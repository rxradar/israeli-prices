# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2027-01-01T15:38:56+00:00): 27/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 419 | 5163 | 16 |  |
| `super-pharm` | `geo-blocked` | 308 | 9596 | 651 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 6260 | 185 |  |
| `carrefour` | `geo-blocked` | 147 | 10951 | 1544 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 608 | 957 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5298 | 940 |  |
| `tiv-taam` | `ok` | 55 | 98 | 30 |  |
| `yochananof` | `ok` | 52 | 11759 | 1537 |  |
| `osher-ad` | `ok` | 24 | 5785 | 824 |  |
| `dor-alon` | `ok` | 158 | 1610 | 316 |  |
| `keshet-teamim` | `ok` | 28 | 4439 | 1905 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `ok` | 8 | 12138 | 1204 |  |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 74 | 2168 | 459 |  |
| `salach-dabach` | `ok` | 12 | 12165 | 2057 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 86 | 3294 | 320 |  |
| `super-bareket` | `ok` | 15 | 4900 | 704 |  |
| `king-store` | `ok` | 48 | 2439 | 252 |  |
| `maayan-2000` | `ok` | 38 | 3165 | 456 |  |
| `meshnat-yosef` | `ok` | 4 | 5877 | 268 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3724 | 547 |  |
| `shuk-hayir` | `ok` | 26 | 1786 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4301 | 468 |  |
| `city-market` | `ok` | 72 | 3028 | 258 |  |
| `victory` | `geo-blocked` | 70 | 9260 | 3800 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 70 | 12304 | 5993 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 8892 | 2969 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
