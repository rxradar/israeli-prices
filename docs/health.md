# Chain health

**Coverage: 31/32 chains implemented** — the full government roster bar Nativ HaHesed, whose portal has returned HTTP 500 since July 2026 (it stays registered and will be enabled when it returns).

**Last nightly check (2026-12-04T15:42:42+00:00): 30/32 reachable.** The check runs from a GitHub-hosted runner outside Israel and fetches every file type of every chain. Daily reachability fluctuates: chains sometimes publish empty or late files, and some small chains publish sporadically — that's the chains' portals, not the library. `geo-blocked` = the portal only answers Israeli IPs (verified through an Israeli proxy). `degraded` = some file types were missing/empty at check time.

| Chain | Status | Stores | Prices | Promos | Note |
|---|---|---|---|---|---|
| `shufersal` | `ok` | 418 | 6461 | 14 |  |
| `super-pharm` | `geo-blocked` | 307 | 9289 | 667 | reachable from Israeli IPs only (verified via proxy) |
| `wolt` | `ok` | 37 | 5975 | 640 |  |
| `carrefour` | `geo-blocked` | 147 | 11075 | 1694 | reachable from Israeli IPs only (verified via proxy) |
| `hatzi-hinam` | `geo-blocked` | 13 | 601 | 864 | reachable from Israeli IPs only (verified via proxy) |
| `rami-levy` | `ok` | 99 | 5296 | 1111 |  |
| `tiv-taam` | `ok` | 54 | 69 | 26 |  |
| `yochananof` | `ok` | 51 | 11842 | 1621 |  |
| `osher-ad` | `ok` | 24 | 5895 | 928 |  |
| `dor-alon` | `ok` | 157 | 3622 | 844 |  |
| `keshet-teamim` | `ok` | 28 | 6339 | 1628 |  |
| `super-cofix` | `degraded` | 34 | — | — | prices: FileNotFound: super-cofix: no PriceFull file | promos: FileNotFound: super-cofix: no PromoFull file |
| `politzer` | `ok` | 8 | 13815 | 1260 |  |
| `stop-market` | `ok` | 11 | 17607 | 2873 |  |
| `fresh-market` | `ok` | 73 | 8297 | 797 |  |
| `salach-dabach` | `ok` | 12 | 12274 | 2042 |  |
| `super-yuda` | `ok` | 26 | 6457 | 415 |  |
| `yellow` | `ok` | 242 | 944 | 780 |  |
| `good-pharm` | `ok` | 85 | 3293 | 260 |  |
| `super-bareket` | `ok` | 15 | 4890 | 698 |  |
| `king-store` | `ok` | 48 | 2322 | 230 |  |
| `maayan-2000` | `ok` | 38 | 3007 | 404 |  |
| `meshnat-yosef` | `ok` | 4 | 5646 | 250 |  |
| `shefa-birkat-hashem` | `ok` | 22 | 4042 | 634 |  |
| `shuk-hayir` | `ok` | 26 | 1696 | 0 |  |
| `super-sapir` | `ok` | 131 | 28 | 1 |  |
| `zol-vebegadol` | `ok` | 35 | 4309 | 517 |  |
| `city-market` | `ok` | 73 | 4026 | 0 |  |
| `victory` | `geo-blocked` | 70 | 8795 | 3800 | reachable from Israeli IPs only (verified via proxy) |
| `mahsanei-hashuk` | `geo-blocked` | 72 | 12527 | 5059 | reachable from Israeli IPs only (verified via proxy) |
| `het-cohen` | `geo-blocked` | 5 | 9010 | 2701 | reachable from Israeli IPs only (verified via proxy) |
| `nativ-hahesed` | `down` | — | — | — | portal still unreachable (PortalError) |
