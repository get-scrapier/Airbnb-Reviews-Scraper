"""Airbnb Reviews Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_airbnb_reviews import AirbnbReviews

listing_url = "https://www.airbnb.com/rooms/REPLACE_ME"

client = AirbnbReviews()  # reads SCRAPIER_API_KEY

for review in client.iter_reviews(listing_url, max_items=200):
    print(review["rating"], review["created_at"], review["text"])
