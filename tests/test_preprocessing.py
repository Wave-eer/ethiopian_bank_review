import pandas as pd
import numpy as np
from scripts.preprocess_data import preprocess_reviews

def test_preprocess_reviews_duplicates():
    # Test duplicate removal by review_id
    data = {
        'review_id': ['1', '2', '2', '3'],
        'review_text': ['Great app', 'Nice', 'Nice', 'Okay'],
        'rating': [5, 4, 4, 3],
        'date': ['2026-06-29 12:00:00', '2026-06-29 13:00:00', '2026-06-29 13:00:00', '2026-06-29 14:00:00']
    }
    df = pd.DataFrame(data)
    result = preprocess_reviews(df)
    assert len(result) == 3
    assert list(result['review_id']) == ['1', '2', '3']

def test_preprocess_reviews_missing_values():
    # Test missing review_text and rating handling
    data = {
        'review_id': ['1', '2', '3', '4', '5'],
        'review_text': ['Great app', np.nan, 'Nice', '   ', 'nan'],
        'rating': [5, 4, np.nan, 3, 2],
        'date': ['2026-06-29', '2026-06-29', '2026-06-29', '2026-06-29', '2026-06-29']
    }
    df = pd.DataFrame(data)
    result = preprocess_reviews(df)
    # Row 1: valid
    # Row 2: nan review_text -> dropped
    # Row 3: nan rating -> dropped
    # Row 4: empty string review_text -> dropped
    # Row 5: 'nan' string review_text -> dropped
    assert len(result) == 1
    assert result.iloc[0]['review_id'] == '1'

def test_preprocess_reviews_date_normalization():
    # Test date normalization to YYYY-MM-DD
    data = {
        'review_id': ['1', '2'],
        'review_text': ['Great app', 'Nice'],
        'rating': [5, 4],
        'date': ['2026/06/29 12:34:56', '2026-06-30T10:00:00Z']
    }
    df = pd.DataFrame(data)
    result = preprocess_reviews(df)
    assert result.iloc[0]['date'] == '2026-06-29'
    assert result.iloc[1]['date'] == '2026-06-30'
