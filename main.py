import requests

def save_to_file(drink):
    try:
        with open("cocktails.txt", "a") as f:
            f.write(f"{drink}\n")
    except Exception as e:
        print(e)

def main():
    while True:
        command = input("What would you like to do \n1. Search and add a drink to collection \n2. See collection:\n")
        if command.isdigit() and (1 <= int(command) <= 2):
            if int(command) == 1:
                try:
                    drink = input("Search a drink")
                    response = requests.get(f"https://www.thecocktaildb.com/api/json/v1/1/search.php?s={drink}")
                    data = response.json()
                    name = data["drinks"][0]["strDrink"]
                    for i, d in enumerate(data["drinks"]):
                        print(f'{i+1}. {d["strDrink"]}')
                    choice = int(input("Choose a choice"))
                    if 1 <= choice-1 <= len(data["drinks"]):
                        chosen_drink = data["drinks"][choice - 1]["strDrink"]
                        print(f"{chosen_drink}: has been added to collection")
                        save_to_file(chosen_drink)
                        break
                    else:
                        print("Invalid choice")
                except Exception:
                    print("Couldn't find a drink")
            else:
                with open("cocktails.txt", "r") as f:
                    text =f.read()
                    print(text)
                    something = input("Continue?")
        else: print("Invalid command")

if __name__ == "__main__":
    main()