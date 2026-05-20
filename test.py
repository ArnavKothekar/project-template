import requests

url = "https://pokeapi.co/api/v2/pokemon/pikachu"

response = requests.get(url, verify=False)

if response.status_code == 200:
    data = response.json()
    print("Name:", data["name"])
    print("Height:", data["height"])
    print("Weight:", data["weight"])
    print("Base experience:", data["base_experience"])
else:
    print("Request failed with status:", response.status_code)