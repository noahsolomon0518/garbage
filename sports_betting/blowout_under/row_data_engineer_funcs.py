def favored_team_diff(row):
    # Determine the favored team based on the odds (lower odds mean favored)
    if row['team1_odds'] < row['team2_odds']:
        # Home team is favored
        return row['team1_score'] - row['team2_score']
    else:
        # Away team is favored
        return row['team2_score'] - row['team1_score']
    
def favored_team_odds(row):
    # Determine the favored team based on the odds (lower odds mean favored)
    if row['team1_odds'] < row['team2_odds']:
        # Home team is favored
        return row['team1_odds']
    else:
        # Away team is favored
        return row['team2_odds']


def unfavored_team_odds(row):
    # Determine the favored team based on the odds (lower odds mean favored)
    if row['team1_odds'] < row['team2_odds']:
        # Home team is favored
        return row['team2_odds']
    else:
        # Away team is favored
        return row['team1_odds']