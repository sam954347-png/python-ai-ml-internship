import pandas as pd

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
try:
    remote = pd.read_csv(url)
    remote.to_csv("tips_local_copy.csv", index=False)
    local = pd.read_csv("tips_local_copy.csv")
    print("Remote shape:", remote.shape)
    print("Local shape:", local.shape)
    print("Same columns:", list(remote.columns) == list(local.columns))
    print("Same values:", remote.equals(local))
except Exception as error:
    print("Could not access URL. Check internet connection:", error)
