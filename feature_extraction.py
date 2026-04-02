import pandas as pd

def extract_features(df):
    df["time"] = pd.to_datetime(df["time"])
    df["time_sec"] = df["time"].dt.floor("s")

    rate = df.groupby(["src_ip", "time_sec"]).size().reset_index(name="packets_per_sec")

    return rate