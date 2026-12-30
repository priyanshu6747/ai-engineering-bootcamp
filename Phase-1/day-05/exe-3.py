# [x] dict of 3 favourite movies, each with year and rating
# [x] save it to movies.json with indent=2
# [x] load it back from the file (not from the variable)
# [x] print only the name of the highest-rated movie (use lambda sorting)

import json
movies = [
    {"name":"dhurandhar","year":2025,"rating":9.0},
    {"name":"doomsday","year":2026,"rating":9.5},
    {"name":"brandnewDay","year":2025,"rating":10}
]
with open("movies.json","w", encoding="utf-8") as f:
    json.dump(movies,f,indent=2)

with open("movies.json","r", encoding="utf-8") as f:
    loaded = json.load(f)

# print(loaded)

by_rating = sorted(loaded, key=lambda m:m["rating"],reverse=True)

print(f"highest rated movie is {by_rating[0]["name"]}")