import requests

from common import CATEGORIES

class Stats:
    ASSISTS = "ast"
    THREE_POINTERS = "fg3m"
    POINTS = "pts"
    REBOUNDS = "reb"


def search_all_pages(request_str):
    data = []
    r = requests.get(request_str)
    meta = r.json()["meta"]
    current_page = meta["current_page"]
    total_pages = meta["total_pages"]
    data.extend(r.json()["data"])
    print("total_pages", total_pages)
    while current_page < total_pages:
        print(current_page)
        current_page += 1
        next_page = request_str + f"&page={current_page}"
        data.extend(requests.get(next_page).json()["data"])
    return data

def get_player_id(player):
    first_name, last_name = player.split(" ")[0], player.split(" ")[1]
    data = search_all_pages(f"https://www.balldontlie.io/api/v1/players?search={last_name}")
    for entry in data:
        if entry["first_name"].lower() == first_name.lower():
            return entry["id"]

def get_player_data(players):
    players = set(players)
    ids = [get_player_id(player) for player in players]
    data = []
    request_str = f"https://www.balldontlie.io/api/v1/stats?per_page=100&start_date=2023-02-15&end_date=2023-04-18"
    for id in ids:
        if not id:
            continue
        request_str += f"&player_ids[]={id}"
    print(request_str)
    return search_all_pages(request_str)



def get_player_stats(players):
    players = set(list(players)[:40])
    print(f"There are {str(len(players))} to be searched.")
    data = get_player_data(players)
    stats = {
        player.lower():{
            Stats.POINTS:[],
            Stats.ASSISTS:[],
            Stats.REBOUNDS:[],
            Stats.THREE_POINTERS:[]
        } for player in players
    }
    for entry in data:
        if entry["min"] and int(entry["min"].split(":")[0]) >= 5:
            name = entry["player"]["first_name"].lower() + " " + entry["player"]["last_name"].lower()
            for stat in (Stats.POINTS, Stats.ASSISTS, Stats.REBOUNDS, Stats.THREE_POINTERS):
                stats[name][stat].append(entry[stat])


    for player in stats.values():
        if player[Stats.POINTS]:
            player[CATEGORIES[0]] = len(list(filter(lambda score: score >= 20, player[Stats.POINTS])))/len(player[Stats.POINTS])
            player[CATEGORIES[1]] = len(list(filter(lambda score: score >= 15, player[Stats.POINTS])))/len(player[Stats.POINTS])
        if player[Stats.THREE_POINTERS]:
            player[CATEGORIES[2]] = len(list(filter(lambda threes: threes >= 2, player[Stats.THREE_POINTERS])))/len(player[Stats.THREE_POINTERS])
        if player[Stats.ASSISTS]:
            player[CATEGORIES[3]] = len(list(filter(lambda assists: assists >= 6, player[Stats.ASSISTS])))/len(player[Stats.ASSISTS])
        if player[Stats.REBOUNDS]:
            player[CATEGORIES[4]] = len(list(filter(lambda rebounds: rebounds >= 8, player[Stats.REBOUNDS])))/len(player[Stats.REBOUNDS])
    return stats

        




