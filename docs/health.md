# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-03T08:45:44+00:00): 30/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6485 | 14 |  |
| `super-pharm` | `geo-blocked` | 307 | 9545 | 685 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 6117 | 613 |  |
| `carrefour` | `geo-blocked` | 147 | 11063 | 1659 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 10039 | 907 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5291 | 1111 |  |
| `tiv-taam` | `ok` | 54 | 69 | 26 |  |
| `yochananof` | `ok` | 51 | 11841 | 1609 |  |
| `osher-ad` | `ok` | 24 | 6254 | 933 |  |
| `dor-alon` | `ok` | 157 | 2143 | 333 |  |
| `keshet-teamim` | `ok` | 28 | 6319 | 1596 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 13809 | 1231 |  |
| `stop-market` | `ok` | 11 | 17618 | 2882 |  |
| `fresh-market` | `ok` | 73 | 9223 | 1456 |  |
| `salach-dabach` | `ok` | 12 | 12271 | 2032 |  |
| `super-yuda` | `ok` | 26 | 6468 | 415 |  |
| `yellow` | `ok` | 242 | 1822 | 744 |  |
| `good-pharm` | `ok` | 85 | 3300 | 250 |  |
| `super-bareket` | `ok` | 15 | 4859 | 688 |  |
| `king-store` | `ok` | 48 | 2304 | 227 |  |
| `maayan-2000` | `ok` | 38 | 2994 | 402 |  |
| `meshnat-yosef` | `ok` | 4 | 5595 | 247 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 3795 | 599 |  |
| `shuk-hayir` | `ok` | 26 | 1541 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4298 | 516 |  |
| `city-market` | `ok` | 73 | 4082 | 0 |  |
| `victory` | `geo-blocked` | 70 | 10410 | 3652 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 72 | 12517 | 4972 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 7265 | 3039 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
