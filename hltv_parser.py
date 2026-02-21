import requests
from bs4 import BeautifulSoup

HLTV_URL = "https://www.hltv.org/matches"

def get_live_matches():
    r = requests.get(HLTV_URL, headers={"User-Agent":"Mozilla/5.0"})
    soup = BeautifulSoup(r.text, "html.parser")
    matches = []
    for m in soup.select(".upcomingMatch"):  # для live матчей можно поменять на ".liveMatch"
        teams = [t.get_text() for t in m.select(".teamName")]
        maps = [mp.get_text() for mp in m.select(".mapName")]
        time_el = m.select_one(".matchTime")
        time = time_el.get_text() if time_el else "—"
        if teams:
            matches.append({
                "teams": teams,
                "maps": maps if maps else ["—"],
                "time": time
            })
    return matches