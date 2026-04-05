import pandas as pd
import numpy as np
import os

#loading
file_path = 'data/trends_clean.csv'

if not os.path.exists(file_path):
    print(f"Error: {file_path} not found. Please run Task 2 first!")
else:
#load csv
    df = pd.read_csv(file_path)
    print("step 1:data exploration")
    
#printing first 5 rows
    print("\nfirst 5 rows of the cleaned data:")
    print(df.head())

    rows, cols = df.shape
    print(f"\ndataframe shape: {rows} rows and {cols} columns.")

    avg_score = np.mean(df['score'])
    avg_comments = np.mean(df['num_comments'])
    
    print(f"\naverage score across all stories: {avg_score:.2f}")
    print(f"average comments across all stories: {avg_comments:.2f}")


    print("\n--- Step 2: NumPy Analytics ---")

#mean, median, std deviation of scores
    scores_array = df['score'].values
    
    score_mean = np.mean(scores_array)
    score_median = np.median(scores_array)
    score_std = np.std(scores_array)

    print(f"Score Stats: Mean={score_mean:.2f}, Median={score_median}, Std Dev={score_std:.2f}")

#highest and lowest scores
    max_score = np.max(scores_array)
    min_score = np.min(scores_array)
    print(f"Score Range: Highest={max_score}, Lowest={min_score}")
#category with the most stories
    top_category = df['category'].value_counts().idxmax()
    category_count = df['category'].value_counts().max()
    print(f"Top Category: {top_category} ({category_count} stories)")
#story with the most comments
    max_comm_idx = df['num_comments'].idxmax()
    top_story_title = df.loc[max_comm_idx, 'title']
    top_story_comments = df.loc[max_comm_idx, 'num_comments']

    print(f"Story with Most Comments: '{top_story_title}' ({top_story_comments} comments)")


    print("\n--- Step 3: Feature Engineering ---")
    df['engagement'] = df['num_comments'] / (df['score'] + 1)
    df['is_popular'] = df['score'] > avg_score

    print("New columns 'engagement' and 'is_popular' added.")

#saving
    output_path = 'data/trends_analysis.csv'
    df.to_csv(output_path, index=False)

    print(f"\nSUCCESS: Analysis complete. Results saved to {output_path}")
    
    print("\nPreview of Analysis Results:")
    print(df[['title', 'score', 'engagement', 'is_popular']].head())

    final_output_path = 'data/trends_analysed.csv'
    
    df.to_csv(final_output_path, index=False)

    print("-" * 40)
    print(f"CONFIRMATION: Analysis complete!")
    print(f"Updated data with new columns saved to: {final_output_path}")
    print("-" * 40)

    popular_count = df['is_popular'].sum()
    print(f"Analysis Summary: Found {popular_count} stories performing above average.")