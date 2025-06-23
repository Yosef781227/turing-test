import pandas as pd
from data_loader import load_data

def host_attribute_with_second_highest_correlation_to_reviews(df_listings: pd.DataFrame, df_reviews: pd.DataFrame) -> str:
    df = df_listings.copy()
    # Prepare columns
    df['host_is_superhost'] = df['host_is_superhost'].map({'t': 1, 'f': 0})
    df['host_identity_verified'] = df['host_identity_verified'].map({'t': 1, 'f': 0})
    df['host_since'] = pd.to_datetime(df['host_since'], errors='coerce')
    df['host_since_num'] = (pd.Timestamp('now') - df['host_since']).dt.days
    attrs = [
        ('host_since_num', 'host_since'),
        ('host_listings_count', 'host_listings_count'),
        ('host_identity_verified', 'host_identity_verified'),
        ('calculated_host_listings_count', 'calculated_host_listings_count'),
        ('host_is_superhost', 'host_is_superhost'),
    ]
    corrs = {}
    for col, orig in attrs:
        if col in df:
            corrs[orig] = abs(df[col].corr(df['number_of_reviews']))
    # Get second highest
    sorted_corrs = sorted(corrs.items(), key=lambda x: x[1], reverse=True)
    if len(sorted_corrs) < 2:
        return ''
    return sorted_corrs[1][0]

# MANDATORY - Explain your solution in plain english here
# 1. Convert categorical columns to numeric where needed.
# 2. For host_since, convert to number of days since hosting.
# 3. Calculate the absolute correlation between each attribute and number_of_reviews.
# 4. Return the attribute with the second highest absolute correlation.

if __name__ == '__main__':
    print('Host attribute with second highest correlation to reviews is: ', host_attribute_with_second_highest_correlation_to_reviews(*load_data())) 