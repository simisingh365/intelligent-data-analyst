# Auto-generated pipeline script (best effort).
# Edit file paths / connection strings as needed.
# Target dataset id: raw_a3e85612

import pandas as pd

df = None

# Step 1: raw — data_raw (raw_a3e85612)
#   schema_hash: d87f789b3468ae410d71a79988609eb0bf1115cbadcb88f68f7fd9af0bcb02cf
#   fingerprint: 564787b749cb8bd662dde8bf7a799529ea5254e9b40720b9913458cb6ee1d595
df = pd.read_csv('D:\\IDA\\data\\churn_data.csv')

# Final output
print('Final shape:', getattr(df, 'shape', None))
# df.to_csv('final_dataset.csv', index=False)
