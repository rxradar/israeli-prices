# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-07T20:34:49+00:00): 30/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6462 | 21 |  |
| `super-pharm` | `geo-blocked` | 307 | 7463 | 728 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 0 | 598 |  |
| `carrefour` | `geo-blocked` | 147 | 11076 | 1697 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 605 | 879 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5278 | 957 |  |
| `tiv-taam` | `ok` | 54 | 69 | 26 |  |
| `yochananof` | `ok` | 51 | 11827 | 1427 |  |
| `osher-ad` | `ok` | 24 | 5872 | 865 |  |
| `dor-alon` | `ok` | 157 | 1809 | 335 |  |
| `keshet-teamim` | `ok` | 28 | 21955 | 2838 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 14558 | 1275 |  |
| `stop-market` | `ok` | 11 | 15222 | 2847 |  |
| `fresh-market` | `ok` | 73 | 8291 | 798 |  |
| `salach-dabach` | `ok` | 12 | 12262 | 2073 |  |
| `super-yuda` | `ok` | 26 | 6459 | 419 |  |
| `yellow` | `ok` | 242 | 829 | 780 |  |
| `good-pharm` | `ok` | 85 | 3255 | 287 |  |
| `super-bareket` | `ok` | 15 | 4868 | 693 |  |
| `king-store` | `ok` | 48 | 2345 | 225 |  |
| `maayan-2000` | `ok` | 38 | 2964 | 414 |  |
| `meshnat-yosef` | `ok` | 4 | 5639 | 259 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 4072 | 597 |  |
| `shuk-hayir` | `ok` | 26 | 1473 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4319 | 516 |  |
| `city-market` | `ok` | 73 | 4077 | 0 |  |
| `victory` | `geo-blocked` | 70 | 9717 | 3990 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 72 | 12525 | 5790 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 10879 | 3063 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
