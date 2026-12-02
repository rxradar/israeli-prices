# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-02T04:05:00+00:00): 26/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6511 | 14 |  |
| `super-pharm` | `geo-blocked` | 307 | 8320 | 791 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 5253 | 0 |  |
| `carrefour` | `geo-blocked` | 147 | 6672 | 1656 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `down` | — | — | — | stores: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | prices: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 | promos: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403 |
| `rami-levy` | `ok` | 99 | 14019 | 2746 |  |
| `tiv-taam` | `ok` | 54 | 69 | 26 |  |
| `yochananof` | `ok` | 51 | 11845 | 1591 |  |
| `osher-ad` | `degraded` | 24 | — | — | prices: FileNotFound: osher-ad: no PriceFull file | promos: FileNotFound: osher-ad: no PromoFull file |
| `dor-alon` | `ok` | 157 | 1099 | 335 |  |
| `keshet-teamim` | `ok` | 28 | 1524 | 2786 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 14572 | 1213 |  |
| `stop-market` | `ok` | 11 | 17622 | 2870 |  |
| `fresh-market` | `ok` | 73 | 9226 | 1451 |  |
| `salach-dabach` | `ok` | 12 | 12263 | 2023 |  |
| `super-yuda` | `ok` | 26 | 6470 | 413 |  |
| `yellow` | `ok` | 242 | 827 | 737 |  |
| `good-pharm` | `ok` | 85 | 3314 | 242 |  |
| `super-bareket` | `ok` | 15 | 4892 | 689 |  |
| `king-store` | `ok` | 48 | 2315 | 219 |  |
| `maayan-2000` | `ok` | 38 | 3039 | 387 |  |
| `meshnat-yosef` | `ok` | 4 | 5630 | 237 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3808 | 572 |  |
| `shuk-hayir` | `ok` | 26 | 1652 | 0 |  |
| `super-sapir` | `ok` | 130 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4299 | 515 |  |
| `city-market` | `ok` | 73 | 4100 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9784 | 3778 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `degraded` | — | 12497 | 4780 | stores: FileNotFound: mahsanei-hashuk: no Stores file |
| `het-cohen` | `degraded` | — | 8988 | 2615 | stores: FileNotFound: het-cohen: no Stores file |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
