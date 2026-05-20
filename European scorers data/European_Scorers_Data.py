import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import numpy as np

# 1. Connection Settings
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

leagues = {
    "Premier League": "GB1",
    "LaLiga": "ES1",
    "Bundesliga": "L1",
    "Serie A": "IT1",
    "Ligue 1": "FR1"
}

# Seasons from 2015 to 2023
seasons = list(range(2023, 2014, -1)) 
all_data = []

print("Starting Scraping Process... Please wait.")

# 2. Scraping Process
for season in seasons:
    for league_name, league_code in leagues.items():
        print(f"Fetching: {league_name} | Season: {season}")
        url = f"https://www.transfermarkt.com/wettbewerb/torschuetzenliste/wettbewerb/{league_code}/saison_id/{season}"
        
        try:
            response = requests.get(url, headers=headers, timeout=20)
            soup = BeautifulSoup(response.content, 'html.parser')
            table = soup.find("table", class_="items")
            
            if table:
                rows = table.find("tbody").find_all("tr", recursive=False)
                for row in rows[:25]:
                    try:
                        cells = row.find_all("td", recursive=False)
                        player_name = row.find("td", class_="hauptlink").text.strip()
                        goal_cells = row.find_all("td", class_="zentriert")
                        goals = goal_cells[-1].text.strip() if goal_cells else "0"
                        
                        all_data.append({
                            "Season": f"{season}/{season+1}",
                            "League": league_name,
                            "Player": player_name,
                            "Goals": goals
                        })
                    except:
                        continue
            time.sleep(1) # delay to avoid blocking
        except Exception as e:
            print(f"Connection Error: {e}")

# 3. Create DataFrame and Save to Excel
if all_data:
    df = pd.DataFrame(all_data)
    
    # Save as Excel file (.xlsx)
    # Make sure you have 'openpyxl' installed: pip install openpyxl
    file_name = "European_Scorers_Data.xlsx"
    df.to_excel(file_name, index=False)
    
    print("\n" + "="*50)
    print("SUCCESS!")
    print(f"File Saved as: {file_name}")
    print(f"Total Rows Collected: {len(df)}")
    print("="*50)
else:
    print("No data collected.")