from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from tqdm import tqdm
import pickle as pkl
import os
import pandas as pd 
options = Options()
options.add_argument("--headless")  # Run in background
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--enable-unsafe-swiftshader")

# Start WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.delete_all_cookies()  # Clears all cookies

# For all games that have interval games before it collect stats.
def rolling_stats(team, year, interval=5, overwrite=False):
    data_points = []
    url = f"https://www.basketball-reference.com/teams/{team}/{year}/gamelog/"
    output_path = f"scraped_data/rolling_team_stat_pkls/{year}_{str(interval)}g_{team}.pkl"
    if os.path.exists(output_path) and not overwrite:
        return pkl.load(open(output_path, "rb"))
    driver.get(url)
    time.sleep(5)
    print(driver.find_element(By.TAG_NAME, "body").get_attribute("outerHTML"))
    WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "team_game_log_reg.1")))
    rows = driver.find_elements(By.XPATH, "//*[starts-with(@id, 'team_game_log_reg.')]")
    #for row_idx in tqdm(range(interval, len(rows))):
    start_idx = interval if type(interval) == int else 2
    for row_idx in tqdm(range(start_idx, len(rows))):
        if interval == "cummulative":
            row_start = rows[0]
        else:
            row_start = rows[row_idx-interval]
        row_end = rows[row_idx-1]
        driver.execute_script("arguments[0].click();", row_start)
        driver.execute_script("arguments[0].click();", row_end)
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "all_team_game_log_reg_sum")))
        #print(driver.find_elements(By.ID, "modal-content")[0].get_attribute("outerHTML"))
        stats = driver.find_elements(By.ID, "modal-content")[0].find_elements(By.TAG_NAME, "td")
        data_point = {}
        for stat in stats:
            if stat.text == "":
                break
            if stat.get_attribute("data-stat") == "team_game_result":
                data_point[str(interval) + "g_win_pct"] = int(stat.text.split("-")[0])/sum([int(i) for i in stat.text.split("-")])
            else:
                data_point[str(interval) + "g_" + stat.get_attribute("data-stat")] = float(stat.text)

        # Get matchup and date
        match = rows[row_idx].find_elements(By.TAG_NAME, "td")
        data_point["date"] = match[1].text
        data_point["home"] = match[2].text != "@"
        data_point["opponent"] = match[3].text
        data_point["team"] = team
        for data in match[4:]:
            try:
                data_point[data.get_attribute("data-stat")] = float(data.text)
            except Exception:
                data_point[data.get_attribute("data-stat")] = data.text


        print(data_point)
        data_points.append(data_point)
  

        close = driver.find_elements(By.ID, "tfooter_team_game_log_reg_sum")[0].find_element(By.TAG_NAME, "button")
        driver.execute_script("arguments[0].click();", close)
        # Wait 6      seconds to prevent rate limit timeout
        time.sleep(6)
    pkl.dump(data_points, open(output_path, "wb"))


if __name__ == "__main__":
    for team in ["DET", "BOS", "CLE", "IND", "CHI"]:
        for i in range(2025, 2018,-1):
            try:
                rolling_stats(team, i,"cummulative")
            except Exception:
                continue

    #df = pd.DataFrame(rolling_stats("BOS", 2024, overwrite=False))
   #df.to_csv("data.csv")