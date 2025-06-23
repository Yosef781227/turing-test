import numpy as np
import pandas as pd
import unittest

import sys
sys.path.append('.')
sys.path.append('..')

class TestMain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df_listings = pd.DataFrame({
            'id': [1, 2, 3, 4, 5],
            'name': ['Modern House', 'Beachside Retreat', 'City Center Studio', 'Cozy Apartment', 'Spacious Loft'],
            'description': ['Charming apt in the heart of the city', 'Spacious house with mod...', '...', '...', '...'],
            'host_id': [123, 456, 789, 1011, 1213],
            'host_is_superhost': ['t', 'f', 't', 'f', 't'],
            'host_identity_verified': ['t', 't', 'f', 'f', 't'],
            'host_since': ['2011-04-10', '2011-04-10', '2010-07-17', '2010-07-04', '2011-08-03'],
            'host_listings_count': [10, 20, 30, 15, 25],
            'calculated_host_listings_count': [10, 20, 28, 15, 22],
            'price': ['$100.00', '$200.00', '$25.00', '$180.00', '$300.00'],
            'neighbourhood_cleansed': ['Hollywood', 'Hollywood', 'South Beach', 'The Loop', 'Pacific Heights'],
            'country': ['US', 'US', 'US', 'US', 'US'],
            'property_type': ['Apartment', 'House', 'Condo', 'Studio', 'House'],
            'room_type': ['Private room', 'Entire home/apt', 'Entire home/apt', 'Private room', 'Entire home/apt'],
            'minimum_nights': [3, 5, 7, 10, 2],
            'review_scores_rating': [4.5, 4.8, 4.9, 4.7, 4.6],
            'review_scores_cleanliness': [4.5, 4.8, 4.9, 4.7, 4.6],
            'review_scores_communication': [4.5, 4.8, 4.9, 4.7, 4.6],
            'review_scores_location': [4.5, 4.8, 4.9, 4.7, 4.6],
            'review_scores_value': [4.5, 4.8, 4.9, 4.7, 4.6],
            'review_scores_accuracy': [4.5, 4.8, 4.9, 4.7, 4.6],
            'number_of_reviews': [10, 20, 30, 25, 25],
        })

        cls.df_reviews = pd.DataFrame({
            'id': [10, 20, 30, 40, 50],
            'listing_id': [1, 2, 3, 4, 5],
            'date': ['2020-01-01', '2020-01-15', '2020-02-01', '2020-03-01', '2020-03-15'],
            'reviewer_id': ['Alice', 'Bob', 'Alice', 'Mike', 'John'],
            'review': ['Great place!', 'Awesome host!', 'Clean and comfortable', 'Perfect location', 'Nice!'],
            'rating': [5, 5, 4, 5, 4],
        })

    @staticmethod
    def float_equals(a, b, epsilon=1e-9):
        return abs(a - b) < epsilon

    def test_task1(self):
        import src.task1 as task1
        result = task1.neighbourhood_with_highest_median_price_diff(self.df_listings.copy(), self.df_reviews.copy())
        self.assertEqual(result, 'Hollywood')

    def test_task2(self):
        import src.task2 as task2
        result = task2.review_score_with_highest_correlation_to_price(self.df_listings.copy(), self.df_reviews.copy())
        self.assertEqual(result, 'review_scores_rating')

    def test_task3(self):
        import src.task3 as task3
        result = task3.prof_nonprof_host_price_diff(self.df_listings.copy(), self.df_reviews.copy())
        self.assertTrue(self.float_equals(result, -401.00, 0.1))

    def test_task4(self):
        import src.task4 as task4
        result = task4.price_premium_for_entire_homes(self.df_listings.copy(), self.df_reviews.copy())
        self.assertTrue(self.float_equals(result, 1400.00, 0.1))

    def test_task5(self):
        import src.task5 as task5
        result = task5.listing_with_best_expected_revenue(self.df_listings.copy(), self.df_reviews.copy())
        self.assertEqual(result, 1)

    def test_task6(self):
        import src.task6 as task6
        result = task6.average_diff_superhost_nonsuperhost_review_score(self.df_listings.copy(), self.df_reviews.copy())
        self.assertTrue(self.float_equals(result, 0.12, 0.1))

    def test_task7(self):
        import src.task7 as task7
        result = task7.host_attribute_with_second_highest_correlation_to_reviews(self.df_listings.copy(), self.df_reviews.copy())
        self.assertEqual(result, 'calculated_host_listings_count')

if __name__ == "__main__":
    unittest.main() 