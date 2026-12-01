
import pandas as pd
from telecom_analytics import clean_data, create_features

def test_clean_data():
    df = pd.DataFrame({
        "Age": [20, 30, None],
        "City": ["Delhi", None, "Delhi"]
    })

    result = clean_data(df)

    assert result["Age"].isnull().sum() == 0
    assert result["City"].isnull().sum() == 0
    assert len(result) == 3

def test_create_features():
    df = pd.DataFrame({
        "Total DL (Bytes)": [1000, 2000],
        "Total UL (Bytes)": [500, 1000],
        "Dur. (ms)": [60000, 120000]
    })

    result = create_features(df)

    assert result["Total_Data"].tolist() == [1500, 3000]
    assert result["Duration_Minutes"].tolist() == [1, 2]
