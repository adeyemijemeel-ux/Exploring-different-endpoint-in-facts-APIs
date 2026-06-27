# =======================================
# Exploring Different Endpoints in Facts APIs
# Random Useless Facts API Project
# Single Python File
# =======================================

import requests


BASE_URL = "https://uselessfacts.jsph.pl/api/v2/facts"


def random_fact():
    url = f"{BASE_URL}/random"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        print("\n RANDOM FACT")
        print("--------------------------")
        print(data["text"])

    else:
        print("Failed to fetch fact.")


def today_fact():
    url = f"{BASE_URL}/today"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        print("\n FACT OF THE DAY")
        print("--------------------------")
        print(data["text"])

    else:
        print("Failed to fetch fact.")


def main():

    while True:

        print("\n========== FACTS MENU ==========")
        print("1. Random Fact")
        print("2. Fact of the Day")
        print("3. Exit")

        choice = input("\nChoose option: ")

        if choice == "1":
            random_fact()

        elif choice == "2":
            today_fact()

        elif choice == "3":
            print("\nProgram closed.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()