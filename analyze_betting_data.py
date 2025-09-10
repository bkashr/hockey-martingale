import pandas as pd
import numpy as np

# Read the betting data
df = pd.read_csv('Hockey_Betting_Data.csv')

print('=== BETTING DATA ANALYSIS ===')
print(f'Total games: {len(df)}')
print()

# Calculate success rates for 5-minute goals
five_min_yes = df['5MG Y/N'].value_counts()
print('5-Minute Goal Results:')
print(five_min_yes)
five_min_success_rate = five_min_yes.get('Yes', 0) / len(df) if 'Yes' in five_min_yes else 0
print(f'5-Minute Goal Success Rate: {five_min_success_rate:.2%}')
print()

# Calculate success rates for 10-minute goals  
ten_min_yes = df['10MG Y/N'].value_counts()
print('10-Minute Goal Results:')
print(ten_min_yes)
ten_min_success_rate = ten_min_yes.get('Yes', 0) / len(df) if 'Yes' in ten_min_yes else 0
print(f'10-Minute Goal Success Rate: {ten_min_success_rate:.2%}')
print()

# Calculate average odds (convert American odds to decimal)
def american_to_decimal(odds):
    if pd.isna(odds):
        return np.nan
    if odds > 0:
        return (odds / 100) + 1
    else:
        return (100 / abs(odds)) + 1

# Calculate average 5-minute goal odds
five_min_odds = df['5 Minute Goal Odds'].dropna()
five_min_decimals = [american_to_decimal(odds) for odds in five_min_odds]
avg_five_min_odds = np.mean(five_min_decimals)
print(f'Average 5-Minute Goal Odds (decimal): {avg_five_min_odds:.3f}')

# Calculate average 10-minute goal odds
ten_min_odds = df['10 Minute Goal Odds'].dropna()
ten_min_decimals = [american_to_decimal(odds) for odds in ten_min_odds]
avg_ten_min_odds = np.mean(ten_min_decimals)
print(f'Average 10-Minute Goal Odds (decimal): {avg_ten_min_odds:.3f}')

print()
print('=== SUMMARY FOR MARTINGALE SIMULATION ===')
print(f'Recommended 5-minute goal probability: {five_min_success_rate:.2%}')
print(f'Recommended 5-minute goal odds: {avg_five_min_odds:.3f}')
print(f'Recommended 10-minute goal probability: {ten_min_success_rate:.2%}')
print(f'Recommended 10-minute goal odds: {avg_ten_min_odds:.3f}')
