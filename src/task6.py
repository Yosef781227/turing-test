import pandas as pd
from data_loader import load_data

def average_diff_superhost_nonsuperhost_review_score(df_listings: pd.DataFrame, df_reviews: pd.DataFrame) -> float:
    df = df_listings.copy()
    superhost = df[df['host_is_superhost'] == 't']['review_scores_rating']
    nonsuperhost = df[df['host_is_superhost'] == 'f']['review_scores_rating']
    return float(superhost.mean() - nonsuperhost.mean())

# MANDATORY - Explain your solution in plain english here
# 1. Select review_scores_rating for superhosts and non-superhosts.
# 2. Calculate the mean for each group.
# 3. Return the difference (superhost - non-superhost).

if __name__ == '__main__':
    print('Average difference in review scores between super and non super hosts is: ', average_diff_superhost_nonsuperhost_review_score(*load_data())) 