# [x] uv init github-stats + uv add requests done
# [x] run with: uv run main.py
# [x] asks for a username with input()
# [x] prints only name, public_repos and followers
# [x] uses .get() so a missing field doesn't crash
# [x] fake username prints "User not found"

import requests

username = input("enter a username: ")

response = requests.get(f"https://api.github.com/users/{username}")
if response.status_code == 404:
    print("User not found")
else:
    data = response.json()
    print(f"Name: {data.get('name')}")
    print(f"Public repos: {data.get('public_repos')}")
    print(f"Followers: {data.get('followers')}")