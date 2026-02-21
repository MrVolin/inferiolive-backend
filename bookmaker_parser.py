import requests
from bs4 import BeautifulSoup

def get_odds():
    url = "https://www.winline.com/matches/cs2"  # пример, можно другой сайт
    r = requests.get(url, headers={"User-Agent":"Mozilla/5.0"})
    soup = BeautifulSoup(r.text, "html.parser")
    matches = []

    for match in soup.select(".match-block"):
        team1 = match.select_one(".team1").text.strip()
        team2 = match.select_one(".team2").text.strip()
        odds1 = float(match.select_one(".odds1").text.strip())
        odds2 = float(match.select_one(".odds2").text.strip())
        matches.append({"teams":[team1, team2], "coefficients": {team1: odds1, team2: odds2}})
    return matches