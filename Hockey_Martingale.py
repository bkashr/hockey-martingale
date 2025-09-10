import random
import pandas as pd

# Read the main CSV file into a DataFrame
file_path_main = 'Hockey_Stats.csv'
print(f"Reading file: {file_path_main}")
df_main = pd.read_csv(file_path_main)
print(f"Main DataFrame shape: {df_main.shape}")

# Read the betting data CSV file into a DataFrame
file_path_betting = 'Hockey_Betting_Data.csv'
print(f"Reading file: {file_path_betting}")
df_betting = pd.read_csv(file_path_betting)
print(f"Betting DataFrame shape: {df_betting.shape}")

def simulate_martingale(
    initial_bet=2.50,
    bankroll=150,
    odds=2.752,  # Real average 5-minute goal odds from betting data
    probability=0.3438,  # Real 5-minute goal success rate (34.38%)
    max_iterations=100
):
    bet = initial_bet
    current_bankroll = bankroll
    results = []

    for _ in range(max_iterations):
        # Simulate the outcome of the parlay (win or lose)
        outcome = random.random() < probability
        
        if outcome:  # Parlay wins
            winnings = bet * (odds - 1)
            current_bankroll += winnings
            bet = initial_bet  # Reset bet to initial size
        else:  # Parlay loses
            current_bankroll -= bet
            bet *= 2  # Double the bet for the next round

            # Stop if bankroll is insufficient for the next bet
            if bet > current_bankroll:
                results.append(current_bankroll)
                break
        
        results.append(current_bankroll)
        
        # Stop if bankroll is depleted
        if current_bankroll <= 0:
            break

    return results

def simulate_martingale_10min(
    initial_bet=2.50,
    bankroll=150,
    odds=1.678,  # Real average 10-minute goal odds from betting data
    probability=0.6875,  # Real 10-minute goal success rate (68.75%)
    max_iterations=100
):
    bet = initial_bet
    current_bankroll = bankroll
    results = []

    for _ in range(max_iterations):
        # Simulate the outcome of the bet (win or lose)
        outcome = random.random() < probability
        
        if outcome:  # Bet wins
            winnings = bet * (odds - 1)
            current_bankroll += winnings
            bet = initial_bet  # Reset bet to initial size
        else:  # Bet loses
            current_bankroll -= bet
            bet *= 2  # Double the bet for the next round

            # Stop if bankroll is insufficient for the next bet
            if bet > current_bankroll:
                results.append(current_bankroll)
                break
        
        results.append(current_bankroll)
        
        # Stop if bankroll is depleted
        if current_bankroll <= 0:
            break

    return results

# Analyze betting data
def analyze_betting_data(df_betting):
    print("=== BETTING DATA SUMMARY ===")
    print(f"Total games analyzed: {len(df_betting)}")
    
    # Calculate success rates from Y/N columns
    five_min_success = df_betting['5MG Y/N'].value_counts()
    ten_min_success = df_betting['10MG Y/N'].value_counts()
    
    five_min_rate = five_min_success.get('Yes', 0) / len(df_betting)
    ten_min_rate = ten_min_success.get('Yes', 0) / len(df_betting)
    
    print(f"5-Minute Goal Success Rate: {five_min_rate:.2%}")
    print(f"10-Minute Goal Success Rate: {ten_min_rate:.2%}")
    
    # Show some sample games
    print("\nSample games:")
    for i in range(min(5, len(df_betting))):
        game = df_betting.iloc[i]
        print(f"  {game['Game']}: 5min={game['5MG Y/N']}, 10min={game['10MG Y/N']}")

print("\n=== MARTINGALE SIMULATION RESULTS ===")
print("Using REAL betting data statistics:")
print("- 5-Minute Goals: 34.38% success rate, 2.752 odds")
print("- 10-Minute Goals: 68.75% success rate, 1.678 odds")
print()

# Run a few sample simulations for 5-minute goals
print("=== 5-MINUTE GOAL STRATEGY SIMULATIONS ===")
for i in range(3):
    print(f"Simulation {i+1}:")
    results_5min = simulate_martingale()
    final_bankroll = results_5min[-1] if results_5min else 0
    print(f"  Final bankroll: ${final_bankroll:.2f}")
    print(f"  Profit/Loss: ${final_bankroll - 150:.2f}")
    print(f"  Iterations: {len(results_5min)}")
    print()

# Run a few sample simulations for 10-minute goals
print("=== 10-MINUTE GOAL STRATEGY SIMULATIONS ===")
for i in range(3):
    print(f"Simulation {i+1}:")
    results_10min = simulate_martingale_10min()
    final_bankroll = results_10min[-1] if results_10min else 0
    print(f"  Final bankroll: ${final_bankroll:.2f}")
    print(f"  Profit/Loss: ${final_bankroll - 150:.2f}")
    print(f"  Iterations: {len(results_10min)}")
    print()

# Analyze betting data
analyze_betting_data(df_betting)