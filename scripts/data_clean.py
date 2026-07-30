import pandas as pd
df = pd.read_csv('data/pl_standard_stats.csv', header = 1)

df = df.rename(columns = {
    "Rk": "rank",
    "Player": "player",
    "Season": "season",
    "Age": "age",
    "Nation": "nationality",
    "Team": "team",
    "Comp": "competition",
    "MP": "matches_played",
    "Min": "minutes",
    "90s": "nineties",
    "Starts": "starts",
    "Subs": "substitute_appearances",
    "unSub": "unused_substitute",
    "Gls": "goals",
    "Ast": "assists",
    "G+A": "goals_assists",
    "G-PK": "non_penalty_goals",
    "PK": "penalty_goals",
    "PKatt": "penalty_attempts",
    "PKm": "penalties_missed",
    "Pos": "position",
    "-9999": "player_id"
})

#separate or remove the name prefixes
df['nationality'] = df['nationality'].str.split().str[-1]

df["competition"] = df["competition"].str.replace(r"^[a-z]+\s+", "", regex=True)

#Fill in statistics for players with zero minutes
stats_columns = [
    "minutes",
    "nineties",
    "goals",
    "assists",
    "goals_assists",
    "non_penalty_goals",
    "penalty_goals",
    "penalty_attempts",
    "penalties_missed",

]
zero_appearances = df["matches_played"].eq(0)
df.loc[zero_appearances, stats_columns] = df.loc[zero_appearances, stats_columns].fillna(0)

# Preserve missing age values
df["age"] = df["age"].astype("Int64")

# Add useful indicator
df["made_appearance"] = df["matches_played"].gt(0)

# Remove source-table ranking
df = df.drop(columns=["rank"])

# Remove exact duplicates
df = df.drop_duplicates()

# Save cleaned data
df.to_csv("pl_standard_stats_cleaned.csv", index=False)