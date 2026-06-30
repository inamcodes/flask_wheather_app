import requests, os

# joke = requests.get("https://official-joke-api.appspot.com/jokes/random")

# print("Setup:     " +joke.json()["setup"])
# print("Punchline: "+joke.json()["punchline"])

API_KEY = os.environ.get("API_KEY")

wheather = requests.get(f"http://api.weatherstack.com/current?access_key={API_KEY}&query=Sukkur")
print(wheather.json())

# currentWheather = wheather.json()['current']
# for key in currentWheather:
#     print(f"{key}: {currentWheather[key]}")

# print("ID:        " + str(wheather.json()["id"]))
# print("Title:     " + wheather.json()["title"])