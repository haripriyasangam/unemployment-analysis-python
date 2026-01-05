def compute_trends(df):
    # Group by date and calculate average unemployment rate
    trend = (
        df.groupby('Date')['Estimated Unemployment Rate (%)']
        .mean()
        .reset_index()
    )

    # Split pre-COVID and during-COVID
    pre_covid = trend[trend['Date'] < '2020-03-01']
    during_covid = trend[trend['Date'] >= '2020-03-01']

    return pre_covid, during_covid

