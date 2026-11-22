import pandas as pd

path = "raspberry-pi/telemetry-bridge/data/fake_telemetry_2026-11-08T03-19-45-619Z.csv"

df = pd.read_csv(path)
print(df.info())
