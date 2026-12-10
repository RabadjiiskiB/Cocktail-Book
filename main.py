import requests

while True:
    try:
        drink = input("Search a drink")
        response = requests.get(f"https://www.thecocktaildb.com/api/json/v1/1/search.php?s={drink}")
        dict = response.json()
        name = dict["drinks"][0]["strDrink"]
        for i in range(len(dict["drinks"])):
            print(f'{i+1}. {dict["drinks"][i]["strDrink"]}')
        type = int(input("Choose a type"))
        if type-1 < len(dict["drinks"]):
            chosen_drink = dict["drinks"][type-1]["strDrink"]
            print(chosen_drink)
            break
        else:
            print("Invalid type")
    except:
        print("Couldn't find a drink")

try:
    with open("cocktails.txt", "a") as f:
        f.write(f"{chosen_drink}\n")
except Exception:
    print(Exception)

# cocktail = dict["drinks"][0]
# for i in range(1, 15):
#     if cocktail[f"strIngredient{i}"] != None:
#         print(f"{cocktail[f"strIngredient{i}"]} : {cocktail[f"strMeasure{i}"]}")