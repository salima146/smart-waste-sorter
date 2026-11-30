import requests
headers = {
    "User-Agent": "SmartWasteSorter/1.0 (educational project)"
}
def identify_known_item(item):

    for category, keywords in category_keywords.items():
        for keyword in keywords:
            if keyword in item:
                return category

    return None
def identify_item(Item):

    response = requests.get(
        "https://www.wikidata.org/w/api.php",
        params={
            "action": "wbsearchentities",
            "search": Item + " device",
            "language": "en",
            "format": "json"
        },
        headers=headers
    )

    data = response.json()
    results = data["search"]

    for result in results:
        description = result.get("description", "").lower()


        if "fruit" in description:
            return "fruit"

        elif "vegetable" in description:
            return "vegetable"

        elif "smartphone" in description or "mobile phone" in description:
            return "electronic"

        elif "computer" in description or "laptop" in description:
            return "electronic"

        elif "battery" in description:
            return "battery"

    return None


print("==============================")
print("      SMART WASTE SORTER!     ")
print("==============================")

Item = input("What are you throwing away today? \nAnswer: ").lower()
category = identify_item(Item)
print("Online identification:", category)

waste_database = {
    "fruits": [
        "banana",
        "apple",
        "orange",
        "mango",
        "dragon fruit"
    ],

    "recycling": [
        "bottle",
        "can",
        "newspaper"
    ],

    "general_waste": [
        "crisps",
        "wrapper",
        "tissue"
    ]
}

category_keywords = {
    "fruit": [
        "apple",
        "banana",
        "orange",
        "mango",
        "kiwi",
        "strawberry",
        "blueberry",
        "raspberry",
        "grape",
        "watermelon",
        "melon",
        "pineapple",
        "pear",
        "peach",
        "plum",
        "cherry",
        "lemon",
        "lime",
        "coconut",
        "avocado",
        "dragon fruit",
        "passion fruit"
    ],

    "vegetable": [
        "carrot",
        "potato",
        "onion",
        "broccoli",
        "cauliflower",
        "cabbage",
        "spinach",
        "lettuce",
        "pepper",
        "cucumber",
        "sweetcorn",
        "peas"
    ],

    "electronic": [
        "phone",
        "iphone",
        "smartphone",
        "mobile",
        "laptop",
        "computer",
        "tablet",
        "ipad",
        "keyboard",
        "mouse",
        "monitor",
        "television",
        "tv"
    ],

    "battery": [
        "battery",
        "batteries"
    ]
}

uncertain_items = {
    "phone": "This may be electronic waste.",
    "laptop":"This may be electronic waste.",
    "battery":"Batteries require specialist recycling.",
    "light bulb":"Light bulbs may require specialist recycling."
    }

if category == "fruit":
    print("Food waste")
    print("Identified as: Fruit")

elif "can" in Item:
    empty = input("Is the can empty? (YES/NO) \nAnswer: ").lower()

    if empty == "yes":
        print("Recycling")

    elif empty == "no":
        print("Empty the can before recycling it.")

    else:
        print("I need a yes/no answer.")

elif "clothes" in Item or "clothing" in Item:
    reusable = input("Are the clothes still reusable? (YES/NO) \nAnswer: ").lower()

    if reusable == "yes":
        print("Consider donating or reusing them instead of throwing them away.")

    elif reusable == "no":
        print("General waste")

    else:
        print("I need a yes/no answer.")

elif "pizza box" in Item:
    contaminated = input("Is the pizza box contaminated with food? (YES/NO) \nAnswer: ").lower()

    if contaminated == "yes":
        print("General Waste")
    elif contaminated == "no":
        print("Recycling")
    else:
        print("Need a Yes/No answer please.")


else:
    found = False

    for category, items in waste_database.items():
        for keyword in items:
            if keyword in Item:

                if category == "fruits":
                    print("Food waste")
                    print("Identified as: Fruit")

                elif category == "recycling":
                    print("Recycling")

                elif category == "general_waste":
                    print("General waste")

                found = True
                break

        if found:
            break

    if not found:
        uncertain_found = False
        for keyword, message in uncertain_items.items():
            if keyword in Item:
                print("I'm not confident enough to classify this automatically.")
                print(message)
                uncertain_found = True
                break
        if not uncertain_found:
            print("I don't recognise this item yet.")
