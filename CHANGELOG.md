# Changelog

## 0.3.1 — 2026-12-01

- Super-Pharm: a response that isn't the file listing (e.g. a block page
  served with a 2xx status) now raises `PortalError` with the HTTP status,
  size and page title, instead of reading as "no files". A genuinely
  empty listing still raises `FileNotFound`.

## 0.3.0 — 2026-12-01

- `PromoFile.by_item_code()` indexes a promotions file by `item_code`, so
  a store's price rows can be joined to their promotions in one lookup.
  Each match comes with the promotion's row for that item, which carries
  the reward. Works for weighted and internal codes too.

## 0.2.0 — 2026-09-01

- GTIN helpers for comparing products across chains: `to_gtin14()`,
  `is_valid_gtin()` and `group_by_gtin()`.
- `PriceItem` / `PromotionItem` expose `gtin` (canonical GTIN-14, or
  `None` for internal and weighted codes) and `is_barcoded`. `item_code`
  stays exactly as published.

## 0.1.1 — 2026-08-27

- Parsing is now streamed element by element (`iterparse`), so a large
  PriceFull snapshot no longer materializes a full DOM in memory
  (~25% lower peak on a 20 MB store file). Behaviour is unchanged.
- HTTP client fails fast on 4xx responses instead of retrying them;
  5xx and transport errors are still retried with backoff.

## 0.1.0 — 2026-08-25

Initial release.

- 31 of the 32 chains on the government price-transparency roster,
  every one verified live end to end (the last one's portal is down).
- Five portal families: self-hosted (Shufersal, Super-Pharm, Wolt,
  Carrefour, Hatzi Hinam), Cerberus (13 chains), Bina (10 chains),
  Laib (3 chains), one-offs.
- Typed models (pydantic) for prices, promotions and stores; grouped
  and flat promotion dialects normalized; Decimal prices, Hebrew
  preserved.
- Handles the wild: UTF-16 and BOM'd files, ZIP archives under .gz
  names, expiring signed URLs, session expiry re-login, placeholder
  NULL files, legacy file-name timestamps.
- Nightly automated health check per chain, committed to docs/health.md.
- Optional pandas export (`.to_df()`), proxy support for the five
  geo-restricted portals.
