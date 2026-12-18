import requests
from requests.exceptions import ConnectionError, Timeout

def save_to_file(drink: str):
    try:
        with open("cocktails.txt", "a") as f:
            f.write(f"{drink}\n")
    except Exception as e:
        print(e)


def search_drink(drink_choice: str) -> list:
    response = requests.get(f"https://www.thecocktaildb.com/api/json/v1/1/search.php?s={drink_choice}", timeout=2)
    data = response.json()
    if data["drinks"] is None: return []
    return [drink["strDrink"] for drink in data["drinks"]]

def choose_a_drink(choice: int, drinks: list):
    if 1 <= choice <= len(drinks):
        chosen_drink = drinks[choice - 1]
        return chosen_drink
    else:
        print("Invalid choice")
    pass

def main():
    while True:
        command = input("What would you like to do \n1. Search and add a drink to collection \n2. See collection:\n")
        if command.isdigit() and (1 <= int(command) <= 2):
            if int(command) == 1:
                try:
                    drink = input("Search a drink: ")
                    drinks = search_drink(drink)
                    if not drinks:
                        print("No drink found")
                    else:
                        for i,d in enumerate(drinks):
                            print(f"{i+1}. {d}")
                        while True:
                            try:
                                choice = int(input("Choose a drink"))
                                chosen_drink = choose_a_drink(choice,drinks)
                                print(f"{chosen_drink}: has been added to collection")
                                save_to_file(chosen_drink)

                            except ValueError:
                                print("Not a number")
                except Timeout:
                    print("Server request timed out. Try again later.")
                except ConnectionError:
                    print("Connection Error")
            else:
                try:
                    with open("cocktails.txt", "r") as f:
                        text = f.read()
                        print(text)
                        something = input("Continue? ")
                except FileNotFoundError:
                    print("Your collection is empty")
        else: print("Invalid command")

if __name__ == "__main__":
    main()