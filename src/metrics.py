def aggregate_counts(joined_df, tract_col="tract"):
    return (
        joined_df
        .groupby(tract_col)
        .size()
        .reset_index(name="count")
    )

def normalize(df, count_col, population_col):
    df["rate"] = df[count_col] / df[population_col]
    return df
