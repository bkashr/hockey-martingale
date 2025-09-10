us
# Hockey Betting Analysis & Martingale Simulation

## Project Overview
This project analyzes hockey betting data to simulate martingale betting strategies using real-world statistics from FanDuel betting data.

## Files Description

### Core Files
- **`Hockey_Martingale.py`** - Main martingale simulation program using real betting data
- **`Hockey_Betting_Data.csv`** - Real betting data from 32+ games with odds and outcomes
- **`Hockey_Stats.csv`** - Team statistics data (32 teams, 27 columns)
- **`hockey analysis.py`** - Additional hockey analysis tools
- **`scrape.py`** - FanDuel data scraper (non-functional, for future development)

### Analysis Files
- **`analyze_betting_data.py`** - Standalone script to analyze betting data statistics

## Current Betting Data Statistics (32 Games)

### 5-Minute Goal Bets
- **Success Rate**: 34.38% (11 wins out of 32 games)
- **Average Odds**: 2.752 decimal (≈ +175 American odds)
- **Strategy**: High risk, high reward

### 10-Minute Goal Bets  
- **Success Rate**: 68.75% (22 wins out of 32 games)
- **Average Odds**: 1.678 decimal (≈ -147 American odds)
- **Strategy**: Lower risk, lower reward per bet

## Martingale Simulation Results

### Key Findings
- **5-Minute Strategy**: High volatility, frequent losing streaks due to low success rate
- **10-Minute Strategy**: More sustainable due to higher success rate
- **Realistic Outcomes**: Simulations now show actual bankroll depletion scenarios

### Simulation Parameters
- **Initial Bankroll**: $150
- **Initial Bet**: $2.50
- **Max Iterations**: 100
- **Bet Doubling**: On losses (classic martingale)

## Data Structure

### Hockey_Betting_Data.csv Columns
- `Date` - Game date
- `Game` - Team matchup
- `5 Minute Goal Odds` - American odds for 5-minute goal
- `5 Minute No Goal Odds` - American odds for no 5-minute goal
- `10 Minute Goal Odds` - American odds for 10-minute goal
- `10 minute No Goal Odds` - American odds for no 10-minute goal
- `5MG Y/N` - Did a goal occur in first 5 minutes? (Yes/No)
- `10MG Y/N` - Did a goal occur in first 10 minutes? (Yes/No)
- `Over/Under` - Total goals line
- `Over Odds` - American odds for over
- `Under Odds` - American odds for under
- `Final Total` - Actual total goals scored
- `Total Goals in Period 1` - Goals in first period
- `Avg Goals/Game` - Optional team averages
- `Special Notes` - Additional context

## Future Enhancements

### 1. Over/Under Categorization
- **High O/U Games (6.5+)**: Analyze early goal patterns
- **Low O/U Games (5.5 or less)**: Different betting dynamics
- **Customized Simulations**: Different martingale parameters per category

### 2. Team-Specific Analysis
- **Offensive Teams**: Higher early goal probability
- **Defensive Teams**: Lower early goal probability
- **Home vs Away**: Different success rates
- **Back-to-Back Games**: Fatigue factors

### 3. Dynamic Odds Integration
- **Game-Specific Odds**: Use actual odds instead of averages
- **Line Movement**: Account for betting market changes
- **Live Betting**: Real-time odds updates

### 4. Advanced Analytics
- **Win Streak Analysis**: Consecutive wins/losses patterns
- **Bankroll Management**: Optimal bet sizing
- **Risk Assessment**: Probability of total loss
- **Profit Optimization**: Best strategies for different bankroll sizes

## Data Accuracy Improvements

### Current Status
- **Sample Size**: 32 games
- **Accuracy Level**: Moderate (small sample)

### Target Improvements
- **100+ Games**: More reliable statistics
- **500+ Games**: Very accurate long-term probabilities
- **Seasonal Data**: Account for league changes
- **Multiple Sportsbooks**: Compare odds across platforms

## Usage Instructions

### Running Simulations
```bash
python Hockey_Martingale.py
```

### Analyzing Data
```bash
python analyze_betting_data.py
```

### Adding New Data
1. Add new games to `Hockey_Betting_Data.csv`
2. Include all required columns
3. Run analysis to update statistics
4. Re-run simulations for updated results

## Key Insights

### Martingale Strategy Reality
- **5-Minute Goals**: High risk due to 34.38% success rate
- **10-Minute Goals**: More sustainable at 68.75% success rate
- **Bankroll Depletion**: Common with consecutive losses
- **Realistic Expectations**: Not a guaranteed profit strategy

### Data-Driven Decisions
- **Real Statistics**: Based on actual betting outcomes
- **Market Odds**: Reflects true probabilities
- **Risk Assessment**: Honest evaluation of strategy viability

## Technical Notes

### Odds Conversion
- **American to Decimal**: Positive odds: (odds/100) + 1, Negative odds: (100/abs(odds)) + 1
- **Decimal to American**: Decimal > 2: (decimal-1) × 100, Decimal < 2: -100/(decimal-1)

### Simulation Logic
- **Win**: Bankroll increases by bet × (odds - 1), reset to initial bet
- **Loss**: Bankroll decreases by bet amount, double bet for next round
- **Stop Conditions**: Bankroll depleted or insufficient funds for next bet

## Contributing

### Adding Data
1. Follow existing CSV format
2. Include all required columns
3. Use consistent naming conventions
4. Add special notes for context

### Code Improvements
1. Maintain backward compatibility
2. Add error handling
3. Include documentation
4. Test with new data

---

*Last Updated: March 2025*
*Data Sample: 32 games from January-March 2025*
