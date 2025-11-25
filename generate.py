import pandas as pd
import gzip
import shutil
import re

# Load file
df = pd.read_csv("ACS Touchpoints 2023-2025.csv", engine='python', on_bad_lines='skip')
df.dropna(how='all', inplace=True)

# Remove HTML tags
def remove_html(text):
    if isinstance(text, str):
        return re.sub(r'<[^>]*>', '', text)
    return text

df = df.applymap(remove_html)

# Split and save
mid = len(df) // 2
df.iloc[:mid].to_csv("ACS Touchpoints 2023-2025part1.csv", index=False)
df.iloc[mid:].to_csv("ACS Touchpoints 2023-2025part2.csv", index=False)

# Compress
for part in ["ACS Touchpoints 2023-2025part1.csv", "ACS Touchpoints 2023-2025part2.csv"]:
    with open(part, 'rb') as f_in:
        with gzip.open(part + ".gz", 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)
