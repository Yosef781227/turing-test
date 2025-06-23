import pandas as pd
from data_loader import load_data

def review_score_with_highest_correlation_to_price(df_listings: pd.DataFrame, df_reviews: pd.DataFrame) -> str:
    df = df_listings.copy()
    df['price'] = df['price'].replace('[\$,]', '', regex=True).astype(float)
    cols = [
        'review_scores_rating',
        'review_scores_accuracy',
        'review_scores_cleanliness',
        'review_scores_checkin',
        'review_scores_communication',
        'review_scores_location',
        'review_scores_value',
    ]
    corrs = {col: abs(df[col].corr(df['price'])) for col in cols if col in df}
    return max(corrs, key=corrs.get)

# MANDATORY - Explain your solution in plain english here
# 1. Clean the price column to ensure it's numeric.
# 2. For each review score column, calculate the absolute correlation with price.
# 3. Return the column with the highest absolute correlation value.

if __name__ == '__main__':
    print('Review score with max correlation to price is: ', review_score_with_highest_correlation_to_price(*load_data())) 