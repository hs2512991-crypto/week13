import json
from datetime import datetime
import hero

try:
    with open("hero_save.json", "r") as f:
        player = json.load(f)
    print(f"Welcome back, {player['name']}!")
except FileNotFoundError:
    name = input("New hero name: ")
    player = hero.new_hero(name)

gold, enemy = hero.adventure()
player["gold"] += gold
player["level"] = hero.level_for(player["gold"])
player["last_played"] = datetime.now().strftime("%Y-%m-%d %H:%M")
print(f"You beat a {enemy} and earned {gold} gold.")

with open("hero_save.json", "w") as f:
    json.dump(player, f, indent=4)

print(f"{player['name']} | Level {player['level']} | Gold: {player['gold']}")
