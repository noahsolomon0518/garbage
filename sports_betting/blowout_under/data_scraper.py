# import requests
# from bs4 import BeautifulSoup
# import pandas as pd

# # Define the URL (Example: OddsPortal)
# URL = "https://www.oddsportal.com/basketball/usa/nba/"

# # Set headers to mimic a browser
# HEADERS = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
# }


# def find_elements_with_class_x(tag, _class):
#     matches = []
    
#     # Check if the current tag has class "x"
#     if _class in tag.get("class", []):
#         matches.append(tag)

#     # Recursively check all children
#     for child in tag.find_all(recursive=False):  # Only direct children to avoid unnecessary deep recursion
#         print(child)
#         matches.extend(find_elements_with_class_x(child, "default-odds-bg-bgcolor"))
    
#     return matches

# # Start search from <body> or another root tag

# # Request the page
# response = requests.get(URL, headers=HEADERS)

# if response.status_code == 200:
#     soup = BeautifulSoup(response.text, "html.parser")
#     results = find_elements_with_class_x(soup.body, "default-odds-bg-bgcolor")
    
#     # Find game rows (modify based on the site's structure)
#     print(results)
  
# else:
#     print("Failed to retrieve data. Status Code:", response.status_code)


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time
import pandas as pd
import row_data_engineer_funcs
import inspect
import pickle as pkl
import os
import matplotlib.pyplot as plt

# Set up Selenium with headless mode (optional for speed)
options = Options()
options.add_argument("--headless")  # Run in background
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

# Start WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Betting odds site (replace with actual URL)
# URL = "https://www.oddsportal.com/basketball/usa/nba-2023-2024/results/"
# OVERWRITE = False
# data = []
# # Load page
# def parse_page_odds(url):
#     driver.get(url)
#     time.sleep(10)  # Allow JavaScript to load
#     for i in range(4):
#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#         WebDriverWait(driver, 8).until(EC.presence_of_element_located((By.CLASS_NAME, 'eventRow')))
#         games = driver.find_elements(By.XPATH, "//*[contains(@class, 'eventRow')]")
#         games = [i.text.split("\n") for i in games]
#         last_date = None
#         for game in games[1:]:
#             if "OT" in game:
#                 continue
#             if len(game) == 13:
#                 data.append(dict(
#                     date=game[0].split(" - ")[0],
#                     team1=game[5],
#                     team1_score=int(game[6]),
#                     team1_odds=float(game[10]),
#                     team2=game[9],
#                     team2_score=int(game[8]),
#                     team2_odds=float(game[11])
#                 ))
#                 last_date = game[0].split(" - ")[0]
#             else:
#                 data.append(dict(
#                     date=last_date,
#                     team1=game[1],
#                     team1_score=int(game[2]),
#                     team1_odds=float(game[6]),
#                     team2=game[5],
#                     team2_score=int(game[4]),
#                     team2_odds=float(game[7])
#                 ))
#         pagination_links = driver.find_elements(By.XPATH, "//*[contains(@class, 'pagination-link')]")
#         next_button = next((el for el in pagination_links if el.text == "Next"))
#         element = WebDriverWait(driver, 20).until(EC.element_to_be_clickable(next_button))
#         ActionChains(driver).move_to_element(element).click().perform()
#         driver.execute_script("arguments[0].click();", next_button)
#     print(len(data))
#     return data
# OVERWRITE = False
# if os.path.exists(f"2023_2024_season.pkl") and not OVERWRITE:
#     parsed_data = pkl.load(open(f"2023_2024_season.pkl", "rb"))
# else:
#     parsed_data = parse_page_odds(f"https://www.oddsportal.com/basketball/usa/nba-2023-2024/results/#/page/1/")
#     pkl.dump(parsed_data, open(f"2023_2024_season.pkl", "wb"))

# df = pd.DataFrame(parsed_data)
# print(df)

# df["date"] = pd.to_datetime(df["date"])
# df["TMP"] = df["date"]             
# df = df[df.TMP.notnull()]                 
# df.drop(["TMP"], axis=1, inplace=True)

# # Simple row tranformations
# _row_data_engineer_funcs = [obj for name, obj in inspect.getmembers(row_data_engineer_funcs) if inspect.isfunction(obj)]
# for func in _row_data_engineer_funcs:
#     df[func.__name__] = df.apply(func, axis=1)


# # Calculate games played within last 4 days
# df_long = pd.melt(df, id_vars=["date"],value_vars=['team1', 'team2'], var_name='home_away', value_name='team')
# df_long = df_long.sort_values(by=['team', "date"])
# df_tmp = df_long.groupby('team').rolling("4D", on="date").count()
# df_tmp = df_tmp.reset_index()
# df_tmp = df_tmp.set_index("level_1")
# df_long['games_last_4_days'] = df_tmp["home_away"]

# # Merge back
# df = df.merge(df_long[['date', 'team', 'games_last_4_days']], 
#                       left_on=['date', 'team1'], 
#                       right_on=['date', 'team'], 
#                       how='left').rename(columns={'games_last_4_days': 'team1_games_last_4_days'}).drop(columns=['team'])

# df = df.merge(df_long[['date', 'team', 'games_last_4_days']], 
#                               left_on=['date', 'team2'], 
#                               right_on=['date', 'team'], 
#                               how='left').rename(columns={'games_last_4_days': 'team2_games_last_4_days'}).drop(columns=['team'])


def parse_historical_team_data(url):
    driver.get(url)
    WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "team_game_log_reg.1")))
    row1 = driver.find_elements(By.ID, "team_game_log_reg.1")[0]
    row2 = driver.find_elements(By.ID, "team_game_log_reg.2")[0]

    driver.execute_script("arguments[0].click();", row1)
    driver.execute_script("arguments[0].click();", row2)
    WebDriverWait(driver, 8).until(EC.presence_of_element_located((By.ID, "all_team_game_log_reg_sum")))

    stats = driver.find_elements(By.ID, "all_team_game_log_reg_sum")[0].find_elements(By.XPATH, "//*[@data-stat='ft']")
    print(stats[1].text)

    

df_2 = parse_historical_team_data("https://www.basketball-reference.com/teams/BOS/2024/gamelog/")



# print(df)
# df.to_csv("data.csv")