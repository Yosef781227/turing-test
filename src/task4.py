import pandas as pd
from data_loader import load_data

def price_premium_for_entire_homes(df_listings: pd.DataFrame, df_reviews: pd.DataFrame) -> float:
    df = df_listings.copy()
    df['price'] = df['price'].replace('[\$,]', '', regex=True).astype(float)
    premiums = []
    for n, group in df.groupby('neighbourhood_cleansed'):
        entire = group[group['room_type'] == 'Entire home/apt']['price']
        other = group[group['room_type'] != 'Entire home/apt']['price']
        if not entire.empty and not other.empty:
            premium = entire.median() - other.median()
            premiums.append(premium)
    return float(pd.Series(premiums).mean()) if premiums else 0.0

# MANDATORY - Explain your solution in plain english here
# 1. Clean the price column to ensure it's numeric.
# 2. For each neighborhood, calculate the median price for entire homes/apartments and for other room types.
# 3. Compute the price premium (difference) for each neighborhood.
# 4. Return the average of these premiums across all neighborhoods.

if __name__ == '__main__':
    print('Price premium for entire homes is: ', price_premium_for_entire_homes(*load_data())) 