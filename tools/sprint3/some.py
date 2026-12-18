import json
from pprint import pprint

with open("game.json") as json_data:
    data = json.load(json_data)
    json_data.close()

pprint(data)

# 1. What was the name of the first person to play the game?
print(f"first person played: {data[0]['name']}")
# 2. What was the name of the last person to play the game?
print(f"last person played: {data[-1]['name']}")
# 3. Who had the highest score?
highest_score = max([person["score"] for person in data])
for person in data:
    if person["score"] == highest_score:
        print(f"Highest score has {person['name']}")
# 4. The names of everyone who played the game directly after Daniel?
prev = ""
for person in data:
    if prev == "Daniel":
        print(f"{person['name']} played after Daniel")
    prev = person["name"]
