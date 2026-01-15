def clean_market(df):
    df = df.fillna(method="ffill")
    df = df.drop_duplicates(subset="Datetime")
    return df