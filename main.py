
import requests

BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

def get_pokemon_info(name):
    url = f"{BASE_URL}{name.lower().strip()}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            pokemon_data = response.json()
            print("Pokemon information retrieved successfully!")
            return pokemon_data

        elif response.status_code == 404:
            print("Pokemon not found!")
            return None

        else:
            print(f"Request failed: {response.status_code}")
            return None

    except requests.exceptions.RequestException as error:
        print(f"Network error: {error}")
        return None


pokemon_name = input("Enter your favourite Pokemon name: ")

result = get_pokemon_info(pokemon_name)

if result:
    print("\n----- Pokemon Details -----")
    print(f"Name: {result['name'].capitalize()}")
    print(f"ID: {result['id']}")
    print(f"Weight: {result['weight']}")
    print(f"Height: {result['height']}")

    print("\n----- Pokemon Stats -----")

    for stat in result['stats']:
        print(f"{stat['stat']['name']}: {stat['base_stat']}")
