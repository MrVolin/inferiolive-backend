from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from hltv_parser import get_live_matches
from bookmaker_parser import get_odds  # нужно будет добавить парсер букмекеров
import asyncio

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

DATA_CACHE = []

async def update_data():
    global DATA_CACHE
    while True:
        live_matches = get_live_matches()    # данные с HLTV
        odds = get_odds()                    # коэффициенты с букмекеров
        # объединяем коэффициенты с матчами
        for match in live_matches:
            for o in odds:
                if match['teams'] == o['teams']:
                    match['coefficients'] = o['coefficients']
        DATA_CACHE = live_matches
        await asyncio.sleep(30)  # обновляем каждые 30 секунд

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(update_data())

@app.get("/live")
def live():
    return DATA_CACHE