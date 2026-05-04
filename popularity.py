import pandas as pd
from google_play_scraper import app
import time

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

market_data = []

print("Fetching Storefront Popularity Metrics...")

for display_name, package_id in app_targets.items():
    print(f"Checking {display_name}...")
    try:
        # app() function gets the main store page data
        info = app(
            package_id,
            lang='en', 
            country='us'
        )
        
        market_data.append({
            'Application': display_name,
            'Category': info['genre'],
            'Total_Downloads': info['installs'],
            'Global_Rating': round(info['score'], 2),
            'Total_Global_Reviews': info['reviews']
        })
        
        time.sleep(1) #delay

    except Exception as e:
        print(f"  [X] Could not fetch data for {display_name}")

if market_data:
    df = pd.DataFrame(market_data)
    
    df = df.sort_values(by='Total_Global_Reviews', ascending=False)
    
    df.to_excel("App_Popularity_Metrics.xlsx", index=False)
    print("\nSUCCESS: Saved to App_Popularity_Metrics.xlsx")