import pandas as pd
from data_loader import load_data

def listing_with_best_expected_revenue(df_listings: pd.DataFrame, df_reviews: pd.DataFrame) -> int:
    df = df_listings.copy()
    reviews = df_reviews.copy()
    df['price'] = df['price'].replace('[\$,]', '', regex=True).astype(float)
    # Only include listings with minimum_nights <= 7
    df = df[df['minimum_nights'] <= 7]
    # Filter reviews from last 12 months
    if 'date' in reviews:
        reviews['date'] = pd.to_datetime(reviews['date'], errors='coerce')
        last_date = reviews['date'].max()
        one_year_ago = last_date - pd.Timedelta(days=365)
        reviews = reviews[reviews['date'] >= one_year_ago]
    # Count reviews per listing
    review_counts = reviews['listing_id'].value_counts()
    # Estimate number of guests: reviews / 0.6
    expected_guests = review_counts / 0.6
    # Expected revenue = expected_guests * price * minimum_nights
    df = df.set_index('id')
    df['expected_guests'] = expected_guests
    df['expected_guests'] = df['expected_guests'].fillna(0)
    df['expected_revenue'] = df['expected_guests'] * df['price'] * df['minimum_nights']
    if df['expected_revenue'].max() == 0:
        return -1
    return int(df['expected_revenue'].idxmax())

# MANDATORY - Explain your solution in plain english here
# 1. Clean the price column and filter listings with minimum_nights <= 7.
# 2. Filter reviews to only those from the last 12 months.
# 3. For each listing, estimate the number of guests as (number of reviews) / 0.6.
# 4. Calculate expected revenue as expected_guests * price * minimum_nights.
# 5. Return the listing id with the highest expected revenue.

if __name__ == '__main__':
    print('Listing with best expected revenue is: ', listing_with_best_expected_revenue(*load_data())) 