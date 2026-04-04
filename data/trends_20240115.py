import requests
import json
import time
import os
from datetime import datetime
#importing libraries

#listing categories
HEADERS = {"User-Agent": "TrendPulse/1.0"}
CATEGORIES = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}
#fetching top 500 story ids
print("Fetching IDs...")
id_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
id_response = requests.get(id_url, headers=HEADERS)
story_ids = id_response.json()[:500]
all_stories = [] #for all stories that match the categories

#loop for one category at a time
for category, keywords in CATEGORIES.items():
    print(f"Now searching for: {category}")
    found_in_this_category = 0
    
#Check each id to see if it fits the category
    for s_id in story_ids:
        if found_in_this_category >= 25: #to stop once we hit 25 for this category
            break 
            
        try:
            item_url = f"https://hacker-news.firebaseio.com/v0/item/{s_id}.json"
            item_response = requests.get(item_url, headers=HEADERS, timeout=5)
            story = item_response.json()

#check for keyword and save if it matches 
            title = story.get('title', "").lower()
            
            is_match = False
            for word in keywords:
                if word.lower() in title:
                    is_match = True
            
            if is_match == True:
                data_package = {
                    "post_id": story.get('id'),
                    "title": story.get('title'),
                    "category": category,
                    "score": story.get('score', 0),
                    "num_comments": story.get('descendants', 0),
                    "author": story.get('by'),
                    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                all_stories.append(data_package)
                found_in_this_category += 1
                print(f"Match {found_in_this_category}/25 found!")

        except:
            print("Skipped one story due to connection error.") #if connection is inturruped, it skips 
            continue

    print(f"Finished {category}. Waiting 2 seconds...")
    time.sleep(2)

#saving
if not os.path.exists('data'):
    os.makedirs('data')
    print("Created 'data' directory.")
file_date = datetime.now().strftime("%Y%m%d")
filename = f"data/trends_{file_date}.json"
with open(filename, 'w') as f:
    json.dump(all_stories, f, indent=4)
print(f"DONE! Collected {len(all_stories)} total stories. Saved to {filename}")