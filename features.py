
def create_features(data):

    data = data.copy()

    if {'Total DL (Bytes)', 'Total UL (Bytes)'}.issubset(data.columns):
        data['Total_Data'] = (
            data['Total DL (Bytes)'] + data['Total UL (Bytes)']
        )

    if 'Dur. (ms)' in data.columns:
        data['Duration_Minutes'] = data['Dur. (ms)'] / 60000

    app_cols = [
        'Social Media DL (Bytes)', 'Google DL (Bytes)',
        'Email DL (Bytes)', 'Youtube DL (Bytes)',
        'Netflix DL (Bytes)', 'Gaming DL (Bytes)',
        'Other DL (Bytes)'
    ]

    available_cols = [c for c in app_cols if c in data.columns]

    if available_cols:
        data['Total_App_Traffic'] = data[available_cols].sum(axis=1)

    return data
