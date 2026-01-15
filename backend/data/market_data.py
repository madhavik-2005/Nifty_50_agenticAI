import yfinance as yf


def fetch_nifty():
    """
    Fetch NIFTY 50 intraday data using fallback tickers.
    Returns a DataFrame or None if data is unavailable.
    """

    tickers = ["^NSEI", "NIFTY50.NS"]

    for ticker in tickers:
        df = yf.download(
            ticker,
            period="1d",
            interval="1m",
            progress=False
        )

        if df is not None and not df.empty:
            df.reset_index(inplace=True)
            return df

    # If all tickers fail
    return None
