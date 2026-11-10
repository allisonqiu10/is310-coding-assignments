
import requests
import json

# Get Pikachu data from PokéAPI
url = "https://pokeapi.co/api/v2/pokemon/pikachu"

response = requests.get(url, timeout=20)
response.raise_for_status()
data = response.json()

# Select the information we want
pikachu = {
    "name": data["name"],
    "id": data["id"],
    "height": data["height"],
    "weight": data["weight"],
    "abilities": [
        ability["ability"]["name"]
        for ability in data["abilities"]
    ],
    "types": [
        pokemon_type["type"]["name"]
        for pokemon_type in data["types"]
    ]
}

print(json.dumps(pikachu, indent=4))

# Save the results
with open("pikachu_data.json", "w") as file:
    json.dump(pikachu, file, indent=4)


# Get Pikachu information from Wikipedia's MediaWiki API
wiki_url = "https://en.wikipedia.org/w/api.php"

wiki_params = {
    "action": "query",
    "prop": "extracts",
    "exintro": True,
    "explaintext": True,
    "titles": "Pikachu",
    "format": "json"
}

try:
    wiki_response = requests.get(
        wiki_url,
        params=wiki_params,
        headers={
            "User-Agent": "IS310-Pokemon-Homework/1.0 (student project)"
        },
        timeout=20
    )
    wiki_response.raise_for_status()

    wiki_data = wiki_response.json()
    pages = wiki_data["query"]["pages"]

    for page in pages.values():
        if "missing" not in page:
            pikachu_wiki = {
                "title": page["title"],
                "page_id": page["pageid"],
                "description": page.get("extract", "")
            }

            print("\nWIKIPEDIA DATA:")
            print(json.dumps(pikachu_wiki, indent=4))

            with open("pikachu_wikipedia.json", "w") as file:
                json.dump(pikachu_wiki, file, indent=4)

except (requests.RequestException, ValueError, KeyError) as error:
    print("Error retrieving Wikipedia data:", error)
