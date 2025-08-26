from dataclasses import dataclass
import numpy as np


class Odds:
    player: str
    bet: str
    odds: int

class Probabilities:

class Parley:
    def __init__(self):

        self.odds = []
        self.probabilities = []
        self.bets = []
        self.net_p = 0
        self.net_profit = 0
        self.expected_profit = 0


    def compute_expected_profit(self):
        net_odds = 1
        net_p = 1
        for odd in self.odds:
            net_odds *= Parley.american_odds_to_decimal(odd)
        for p in self.probabilities:
            net_p *= p
        self.net_profit = net_odds
        self.net_p = net_p
        self.expected_profit = net_odds * net_p
        return self.expected_profit

    def to_data(self):
        return {
            "bets": self.bets,
            "net_p": self.net_p,
            "net_profit": self.net_profit,
            "expected_profit": self.expected_profit
        }


    @staticmethod
    def american_odds_to_decimal(odd):
        if odd<0:
            return 1 + 100/abs(odd)
        else:
            return odd/100


def simulate_parley(odds_data, probability_data, parley_length = 5):
    parley = Parley()
    for parley_leg_idx in range(parley_length):
        retry = True
        while retry:
            category = np.random.choice(list(set(CATEGORIES).difference(set(SKIP))))
            player_choice_idx = np.random.randint(len(odds_data[category]))
            player = odds_data[category][player_choice_idx]
            if player["name"].lower() not in probability_data or category not in probability_data[player["name"].lower()] or player["name"]+"_"+category in parley.bets:
                continue
            else:
                parley.odds.append(int(player["odds"]))
                parley.bets.append(player["name"]+"_"+category)
                parley.probabilities.append(probability_data[player["name"].lower()][category])
                retry = False
        

    parley.compute_expected_profit()
    parley.bets.sort()
    return parley


class ParleyBuilder:
    def __init__(self) -> None:
        pass


    def compute_odds(self):
        """Overwrite this function to compile the list of parley bets are their odds. Returns """
        pass

    def compute_probabilities(self):
        """Overwrite this function to compile the list of probabilities for each parley."""
        pass

    def simulate_parley(odds_data, probability_data, parley_length = 5):
        parley = Parley()
        for parley_leg_idx in range(parley_length):
            retry = True
            while retry:
                category = np.random.choice(list(set(CATEGORIES).difference(set(SKIP))))
                player_choice_idx = np.random.randint(len(odds_data[category]))
                player = odds_data[category][player_choice_idx]
                if player["name"].lower() not in probability_data or category not in probability_data[player["name"].lower()] or player["name"]+"_"+category in parley.bets:
                    continue
                else:
                    parley.odds.append(int(player["odds"]))
                    parley.bets.append(player["name"]+"_"+category)
                    parley.probabilities.append(probability_data[player["name"].lower()][category])
                    retry = False
            

        parley.compute_expected_profit()
        parley.bets.sort()
        return parley


