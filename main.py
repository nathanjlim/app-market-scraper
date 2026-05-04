import pandas as pd
from google_play_scraper import Sort, reviews
import time
import random

app_targets = {
    "Coursera Al Mentor": "org.coursera.android",
    "Socratic by Google": "com.google.socratic",
    "Khan Academy": "org.khanacademy.android",
    "Duolingo": "com.duolingo",
    "Grammarly": "com.grammarly.android.keyboard",
    "Betterment": "com.betterment",
    "Cleo": "com.meetcleo.cleo",
    "Ada Health": "com.ada.app",
    "MyFitnessPal": "com.myfitnesspal.android",
    "ChatGPT": "com.openai.chatgpt",
    "Spotify": "com.spotify.music",
    "Netflix": "com.netflix.mediaclient",
    "Notion Al": "com.artlabs.notion"
}

all_data = []

print("RUNNING...")
for display_name, package_id in app_targets.items():
    print(f"Parsing {display_name}...")
    try:
        # put small amount first in case of google's firewall
        result, _ = reviews(
            package_id,
            lang='en',
            country='us',
            sort=Sort.MOST_RELEVANT, #THIS TAKES MOST TRUSTWORTHY REVIEWS (NOT RNG)
            count=30 
        )
        
        if result:
            df = pd.DataFrame(result)
            df['App_Source'] = display_name
            df['word_count'] = df['content'].apply(lambda x: len(str(x).split()))
            
            df = df[ #removing bot posts and spam likes
                (df['thumbsUpCount'] >= 2) &    
                (df['appVersion'].notnull()) &  
                (df['word_count'] >= 15)        
            ]
            all_data.append(df)
            print(f"Success: {len(df)} reviews.")
        else:
            print(f"Returned 0 reviews.") #check if ip blocked (firewall)

        #bypassing bot detection
        wait_time = random.uniform(2, 5)
        time.sleep(wait_time)

    except Exception as e:
        print(f"Error: {e}")

if all_data:
    pd.concat(all_data).to_excel("AI_Final_Reviews.xlsx", index=False)
    print("\nDONE: AI_Final_Reviews.xlsx created.")