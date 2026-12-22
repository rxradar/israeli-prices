# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-22T14:50:02+00:00): 19/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 417 | 6478 | 15 |  |
| `super-pharm` | `down` | — | — | — | stores: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | prices: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (522 bytes) | promos: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (5 |
| `wolt` | `ok` | 37 | 6139 | 529 |  |
| `carrefour` | `geo-blocked` | 147 | 10974 | 1911 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `degraded` | — | 5305 | 974 | stores: FileNotFound: rami-levy: no Stores file |
| `tiv-taam` | `ok` | 54 | 54 | 23 |  |
| `yochananof` | `ok` | 52 | 11770 | 1541 |  |
| `osher-ad` | `degraded` | — | 5818 | 822 | stores: FileNotFound: osher-ad: no Stores file |
| `dor-alon` | `ok` | 158 | 1792 | 331 |  |
| `keshet-teamim` | `ok` | 28 | 12820 | 1906 |  |
| `super-cofix` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'SuperCofixApp' | prices: PortalError: cerberus: login rejected for user 'SuperCofixApp' | promos: PortalError: cerberus: login rejected for user 'SuperCofixApp' |
| `politzer` | `down` | — | — | — | stores: FileNotFound: politzer: no Stores file | prices: FileNotFound: politzer: no PriceFull file | promos: FileNotFound: politzer: no PromoFull file |
| `stop-market` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Stop_Market' | prices: PortalError: cerberus: login rejected for user 'Stop_Market' | promos: PortalError: cerberus: login rejected for user 'Stop_Market' |
| `fresh-market` | `ok` | 73 | 4702 | 1067 |  |
| `salach-dabach` | `ok` | 12 | 16310 | 2052 |  |
| `super-yuda` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'yuda_ho' | prices: PortalError: cerberus: login rejected for user 'yuda_ho' | promos: PortalError: cerberus: login rejected for user 'yuda_ho' |
| `yellow` | `down` | — | — | — | stores: PortalError: cerberus: login rejected for user 'Paz_bo' | prices: PortalError: cerberus: login rejected for user 'Paz_bo' | promos: PortalError: cerberus: login rejected for user 'Paz_bo' |
| `good-pharm` | `ok` | 85 | 3238 | 337 |  |
| `super-bareket` | `ok` | 15 | 4920 | 709 |  |
| `king-store` | `ok` | 48 | 2430 | 251 |  |
| `maayan-2000` | `ok` | 38 | 3124 | 425 |  |
| `meshnat-yosef` | `ok` | 4 | 5665 | 261 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3789 | 558 |  |
| `shuk-hayir` | `ok` | 26 | 1676 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 0 |  |
| `zol-vebegadol` | `ok` | 35 | 4305 | 491 |  |
| `city-market` | `ok` | 73 | 4054 | 0 |  |
| `victory` | `down` | — | — | — | stores: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 attempts: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011) | prices: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 att |
| `mahsanei-hashuk` | `down` | — | — | — | stores: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 attempts: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011) | prices: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 att |
| `het-cohen` | `down` | — | — | — | stores: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 attempts: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011) | prices: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 att |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
