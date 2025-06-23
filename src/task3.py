import pandas as pd
from data_loader import load_data

def prof_nonprof_host_price_diff(df_listings: pd.DataFrame, df_reviews: pd.DataFrame) -> float:
    df = df_listings.copy()
    df['price'] = df['price'].replace('[\$,]', '', regex=True).astype(float)
    # Count unique neighborhoods per host
    host_neigh = df.groupby('host_id')['neighbourhood_cleansed'].nunique()
    prof_hosts = host_neigh[host_neigh > 5].index
    # Professional hosts
    prof_prices = df[df['host_id'].isin(prof_hosts)]['price']
    # Non-professional hosts
    nonprof_prices = df[~df['host_id'].isin(prof_hosts)]['price']
    return prof_prices.mean() - nonprof_prices.mean()

# MANDATORY - Explain your solution in plain english here
# 1. Clean the price column to ensure it's numeric.
# 2. Identify professional hosts as those with listings in more than 5 neighborhoods.
# 3. Calculate the average price for professional and non-professional hosts.
# 4. Return the difference (professional - non-professional).

if __name__ == '__main__':
    print('Professional Host Analysis: ', prof_nonprof_host_price_diff(*load_data())) 