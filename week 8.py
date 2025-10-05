"""
Author:Muluk Muktar
Program:Import Data
Date: 5 - Oct -2025.
"""
import pandas as pd

# Load the full metadata.csv file
df = pd.read_csv("metadata.csv")

# Drop rows missing essential info
df = df.dropna(subset=['title', 'publish_time'])

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Drop rows with invalid dates
df = df.dropna(subset=['publish_time'])

# Extract year
df['year'] = df['publish_time'].dt.year

# Filter for 2019 publications
df_2019 = df[df['year'] == 2019]

# Filter titles with COVID-related keywords
keywords = ['covid', 'coronavirus', 'sars-cov-2', '2019-ncov']
mask = df_2019['title'].str.lower().str.contains('|'.join(keywords), na=False)
df_covid_2019 = df_2019[mask]

# Add abstract word count column
df_covid_2019['abstract_word_count'] = df_covid_2019['abstract'].fillna('').apply(lambda x: len(x.split()))

# Select relevant columns
columns = ['title', 'authors', 'journal', 'publish_time', 'year', 'source_x', 'abstract_word_count']
df_final = df_covid_2019[columns]

# Save to CSV
df_final.to_csv("metadata_2019_covid_sample.csv", index=False)

print(f"✅ Saved {len(df_final)} rows to 'metadata_2019_covid_sample.csv'")
