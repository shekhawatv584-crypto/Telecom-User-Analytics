def create_features(data):
    data = data.copy()

    if {'Total DL (Bytes)', 'Total UL (Bytes)'}.issubset(data.columns):
        data['Total_Data'] = (
            data['Total DL (Bytes)'] + data['Total UL (Bytes)']
        )

    if 'Dur. (ms)' in data.columns:
        data['Duration_Minutes'] = data['Dur. (ms)'] / 60000

    app_cols = [
        'Social Media DL (Bytes)',
        'Google DL (Bytes)',
        'Email DL (Bytes)',
        'Youtube DL (Bytes)',
        'Netflix DL (Bytes)',
        'Gaming DL (Bytes)',
        'Other DL (Bytes)'
    ]

    available = [col for col in app_cols if col in data.columns]

    if available:
        data['Total_App_Traffic'] = data[available].sum(axis=1)

    return data
