# Changelog

All notable changes to `scrapier-airbnb-reviews` are recorded here. This
project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `airbnb-reviews` endpoint.

### Added

- `AirbnbReviews` and `AsyncAirbnbReviews`, with identical surfaces.
- `reviews`, `iter_reviews` and `reviews_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-airbnb-reviews` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `url` for the wire's `urls`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- ``text`` is the original and ``localized_text`` the translation, so a
review written in another language gives you both.

- ``response`` holds the host's reply rather than a separate row, so you
do not have to stitch threads together.

[0.1.0]: https://github.com/devscraper-007/scrapier-airbnb-reviews/releases/tag/v0.1.0
