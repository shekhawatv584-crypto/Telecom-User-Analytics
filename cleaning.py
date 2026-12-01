
import pandas as pd
import numpy as np

def clean_data(data):

    data = data.copy()
    data = data.drop_duplicates()
    data = data.replace([np.inf, -np.inf], np.nan)

    num_cols = data.select_dtypes(include=np.number).columns

    for col in num_cols:
        data[col] = data[col].fillna(data[col].mean())

    cat_cols = data.select_dtypes(include="object").columns

    for col in cat_cols:
        if data[col].isnull().any() and not data[col].mode().empty:
            data[col] = data[col].fillna(data[col].mode()[0])

    return data
