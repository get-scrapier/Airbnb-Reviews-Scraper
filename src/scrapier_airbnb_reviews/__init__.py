"""Official Python client for the Scrapier ``airbnb-reviews`` endpoint.

Scrape the reviews on any Airbnb listing, with the host's replies.

Walks the reviews on an Airbnb listing, including the host's response
where there is one, and both the original and localized text.

::

    from scrapier_airbnb_reviews import AirbnbReviews

    client = AirbnbReviews(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    for review in client.iter_reviews(listing_url, max_items=200):
        print(review["rating"], review["created_at"], review["text"])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncAirbnbReviews` is the same surface, awaited.

One package per endpoint: this one wraps ``airbnb-reviews`` and nothing
else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncAirbnbReviews
from .client import AirbnbReviews
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "AirbnbReviews",
    "AsyncAirbnbReviews",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]
