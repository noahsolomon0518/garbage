from requests_html import HTMLSession
import random
import pandas as pd
from historical_odds import get_player_stats
from dataclasses import dataclass
import numpy as np
from common import SKIP, CATEGORIES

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


session = HTMLSession(browser_args=[
    "--no-sandbox", 
    "--user-agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'", 
    '--api_key 305a8cee-49c4-4f3c-a959-dc03521c4abf',
    '--url https://quotes.toscrape.com/']
)

IGNORED = [
    "More wagers",
    "Show more"
]





def is_number(x):
    try:
        int(x)
        return True
    except:
        return False


def compile_odds(r: HTMLSession):
    spans = r.html.find("#main > div > div > div > div > div > ul >* span")
    #spans = parent.html.find("li > div > div > div > div > div > div > div > span")
    odds = {category:[] for category in CATEGORIES}
    current_category = None
    current_player = None
    for span in spans:
        text = span.text
        if text in IGNORED:
            continue
        if text in CATEGORIES:
            current_category = text
            continue
        if current_category in SKIP:
            continue
        
        # At this point we either have a player or odds
        assert(current_category)
        if is_number(text):
            assert(current_player)
            odds[current_category].append({"name":current_player, "odds":int(text)})
            current_player = None
        else:
            current_player = text.lower()
    
    return odds
            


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




import requests
    
    





url = "https://sportsbook.fanduel.com/navigation/nba?tab=parlay-builder"
r = session.get(url='https://proxy.scrapeops.io/v1/',
  params={
      'api_key': '305a8cee-49c4-4f3c-a959-dc03521c4abf',
      'url': 'https://sportsbook.fanduel.com/navigation/nba?tab=parlay-builder/', 
      'render_js': 'true', 
  })

print(r)
script = """
        () => {
                function simulateMouseClick(targetNode) {
                  function triggerMouseEvent(targetNode, eventType) {
                      var clickEvent = document.createEvent('MouseEvents');
                      clickEvent.initEvent(eventType, true, true);
                      targetNode.dispatchEvent(clickEvent);
                  }
                  ["mouseover", "mousedown", "mouseup", "click"].forEach(function(eventType) { 
                      triggerMouseEvent(targetNode, eventType);
                  });
                }
                elements = document.querySelectorAll("div[role=button][data-test-id]")
                for (i = 0; i < elements.length; ++i) {
                    simulateMouseClick(elements[i])
                }  
                return elements.length
              }
        
         """
# response = r.html.render(script = script, sleep = random.random())
response = r.html.render(script = script, sleep = random.random(), timeout = 300000)
#response = r.html.render(sleep = random.random(), timeout = 30000)
print(r)
odds = compile_odds(r)
print(odds)
players = set([player["name"] for category in odds for player in odds[category]])
hist_odds = get_player_stats(players)
parleys = []
for i in range(100000):
    parleys.append(simulate_parley(odds, hist_odds).to_data())

df = pd.DataFrame(parleys)
df = df[df["net_p"] >= 0.10]
df = df.sort_values(by = "expected_profit", ascending = False)
df.to_csv("bet.csv")






