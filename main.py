import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


resources = data.resources
recipes = data.recipes

sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()


def main():
    while True:
        choice = input("What would you like? (small/ medium/ large/ off/ report): ").lower()

        if choice == "off":
            break

        if choice == "report":
            print(f"Bread: {resources['bread']} slice(s)")
            print(f"Ham: {resources['ham']} slice(s)")
            print(f"Cheese: {resources['cheese']} pound(s)")
            continue

        if choice in recipes:
            sandwich = recipes[choice]

            if not sandwich_maker_instance.check_resources(sandwich["ingredients"]):
                continue

            payment = cashier_instance.process_coins()

            if cashier_instance.transaction_result(payment, sandwich["cost"]):
                sandwich_maker_instance.make_sandwich(choice, sandwich["ingredients"])


if __name__ == "__main__":
    main()
