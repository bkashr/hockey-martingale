import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

# URL of the FanDuel website (example URL, you need to update it with the actual URL)
url = 'https://www.fanduel.com/hockey'

# Send a request to the website
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

# Function to scrape data
def scrape_fanduel():
    # Find the relevant data on the page
    # You need to inspect the FanDuel website to find the correct HTML structure and classes/IDs
    games = soup.find_all('div', class_='game-class')  # Update with the actual class/ID

    data = []
    for game in games:
        date = datetime.now().strftime('%m/%d/%Y')
        teams = game.find('div', class_='teams-class').text  # Update with the actual class/ID
        over_under = game.find('div', class_='over-under-class').text  # Update with the actual class/ID
        over_odds = game.find('div', class_='over-odds-class').text  # Update with the actual class/ID
        under_odds = game.find('div', class_='under-odds-class').text  # Update with the actual class/ID
        five_min_goal_odds = game.find('div', class_='five-min-goal-odds-class').text  # Update with the actual class/ID
        five_min_no_goal_odds = game.find('div', class_='five-min-no-goal-odds-class').text  # Update with the actual class/ID
        ten_min_goal_odds = game.find('div', class_='ten-min-goal-odds-class').text  # Update with the actual class/ID
        ten_min_no_goal_odds = game.find('div', class_='ten-min-no-goal-odds-class').text  # Update with the actual class/ID

        data.append({
            'Date': date,
            'Game': teams,
            '5 Minute Goal Odds': five_min_goal_odds,
            '5 Minute No Goal Odds': five_min_no_goal_odds,
            '10 Minute Goal Odds': ten_min_goal_odds,
            '10 minute No Goal Odds': ten_min_no_goal_odds,
            'Over/Under': over_under,
            'Over Odds': over_odds,
            'Under Odds': under_odds
        })

    return data

# Scrape the data
scraped_data = scrape_fanduel()

# Load the existing CSV file
file_path = 'c:/Users/ryanb/Downloads/Hockey_Betting_Data.csv'
df = pd.read_csv(file_path)

# Convert scraped data to DataFrame
df_scraped = pd.DataFrame(scraped_data)

# Append the new data to the existing DataFrame
df = df.append(df_scraped, ignore_index=True)

# Save the updated DataFrame back to the CSV file
df.to_csv(file_path, index=False)

print("Data scraped and saved successfully.")