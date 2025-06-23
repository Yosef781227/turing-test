import pandas as pd
from data_loader import load_data

import utils.transport
import utils.session
def neighbourhood_with_highest_median_price_diff(df_listings: pd.DataFrame, df_reviews: pd.DataFrame) -> str:
    # Clean price column
    df = df_listings.copy()
    df['price'] = df['price'].replace('[\$,]', '', regex=True).astype(float)
    # Group by neighborhood and superhost status, calculate median price
    medians = df.groupby(['neighbourhood_cleansed', 'host_is_superhost'])['price'].median().unstack()
    # Calculate difference (t - f)
    medians['diff'] = medians.get('t', 0) - medians.get('f', 0)
    # Find neighborhood with largest absolute difference
    result = medians['diff'].abs().idxmax()
    return result

# MANDATORY - Explain your solution in plain english here

# 1. Clean the price column to ensure it's numeric.
# 2. Group by neighborhood and superhost status, then calculate the median price for each group.
# 3. Compute the difference in median price between superhosts and non-superhosts for each neighborhood.
# 4. Return the neighborhood with the largest absolute median price difference.

if __name__ == '__main__':
    print('Neighborhood with highest price difference: ', neighbourhood_with_highest_median_price_diff(*load_data())) 