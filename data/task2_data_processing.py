import pandas as pd
import os
import glob
from datetime import datetime

#locate json file
folder_path = 'data'
json_files = glob.glob(os.path.join(folder_path, "*.json"))

if not json_files:
    print("No JSON files found in the data folder! Did you run Task 1?")
else:
#most recent file found
    latest_file = max(json_files, key=os.path.getctime)
    df = pd.read_json(latest_file)
    
    initial_count = len(df)
    print(f"Step 1: Loaded {initial_count} rows from {latest_file}")

#remove duplicates
    df = df.drop_duplicates(subset=['post_id'])
#drop rows if value missing
    df = df.dropna(subset=['post_id', 'title', 'score'])
#data type 
    df['score'] = df['score'].astype(int)
    df['num_comments'] = df['num_comments'].astype(int)
#keep score is 5 or more
    df = df[df['score'] >= 5]
#remove extra spaces
    df['title'] = df['title'].str.strip()
    final_count = len(df)
    print(f"Step 2: Cleaning Complete. {final_count} rows remaining.")
    #save cleaned data and view
    print("\nPreview of Cleaned Data:")
    print(df.head())

#saving as csv
    csv_path = "data/trends_clean.csv"
    df.to_csv(csv_path, index=False)
    print("-" * 40)
    print(f"CONFIRMATION: Cleaned data saved to {csv_path}")
    print(f"Total rows saved: {len(df)}")
    print("-" * 40)

#print summary
    print("\n--- Summary: Stories Per Category ---")
    print(df['category'].value_counts())