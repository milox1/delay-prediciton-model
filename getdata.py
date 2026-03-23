import requests, dotenv, os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime 
from collections import Counter

dotenv.load_dotenv()

API_KEY = os.getenv("ZTM_API_KEY")
REQUEST_TEMPLATE  = "https://api.um.warszawa.pl/api/action/busestrams_get/?resource_id="
REQUEST_ID = "f2e5503e-927d-4ad3-9500-4ab9e55de590"
API_KEY_REQUEST  = f"&apikey={API_KEY}"
BUS_GPS_REQUEST = "&type=1"


def displayGTFSRoutes():
    routes = pd.read_csv("./gtfsData/shapes.txt")
    groupedRoutes = routes.groupby('shape_id')
    groupedRoutesDic = {}
    for sid, group in groupedRoutes:
        groupedRoutesDic[sid]  = group[['shape_pt_lat', 'shape_pt_lon']].values
    
    fig, ax = plt.subplots(figsize=(10, 8))
    for a, b in groupedRoutesDic.items():
        ax.plot(b[:, 1], b[:, 0], label=f"Trasa {a}")

    ax.grid(True)
    plt.legend()
    plt.show()


def getAPILocData():
    currentLocs= requests.get(f"{REQUEST_TEMPLATE}{REQUEST_ID}{API_KEY_REQUEST}{BUS_GPS_REQUEST}")
    currentLines = []
    for x in currentLocs.json()["result"]:
        lastUpdateDate = datetime.strptime(x["Time"], "%Y-%m-%d %H:%M:%S")
        deltaTime = datetime.now() - lastUpdateDate
        if deltaTime.total_seconds() < 400:
            currentLines.append(x["Lines"])
            print(x)

    counterLines = Counter(currentLines)
    for x in counterLines.most_common(50):
        print(x)


displayGTFSRoutes()