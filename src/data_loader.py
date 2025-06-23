import pandas as pd
import os

def load_data():
    listings_path = os.path.join(os.path.dirname(__file__), '..', 'listings.csv')
    reviews_path = os.path.join(os.path.dirname(__file__), '..', 'reviews.csv')
    try:
        df_listings = pd.read_csv(listings_path)
    except Exception:
        df_listings = pd.DataFrame()
    try:
        df_reviews = pd.read_csv(reviews_path)
    except Exception:
        df_reviews = pd.DataFrame()
    return df_listings, df_reviews 