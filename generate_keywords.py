"""
generate_keywords.py
--------------------
Fills the "keywords" column in food.csv automatically.

It looks at each place's dishes and category and adds simple tags like
"noodles", "soup", "spicy", "drinks" or "group". The search uses these tags,
so people can ask in a general way ("something spicy", "got soup?",
"minum apa?") and still find the right places.

Run it again every time you add or change places in food.csv:
    python generate_keywords.py

To add a new tag, add a line to TAG_RULES or CATEGORY_TAGS below.
"""

import csv
import re

from food_search import DATA_FILE

# tag: if ANY of these words is in the place's dishes or name, add the tag
TAG_RULES = {
    "noodles": ["mee", "noodle", "kampua", "laksa", "kway teow", "kuey teow", "bihun",
                "pan mee", "ramen", "hor fun", "kolo", "hung ngang", "zao cai fen"],
    "rice": ["rice", "nasi", "biryani"],
    "porridge": ["porridge", "bubur"],
    "soup": ["soup", "laksa", "tom yam", "steamboat", "hotpot", "shabu", "porridge",
             "bubur", "pian sip", "yun tun", "mee sua"],
    "spicy": ["sambal", "spicy", "curry", "tom yam", "penyet", "rendang", "laksa",
              "masak hitam", "kacangma"],
    "chicken": ["chicken", "ayam", "drumstick", "penyet"],
    "beef": ["beef", "sapi", "daging", "oxtail"],
    "lamb": ["lamb", "kambing"],
    "pork": ["pork", "char siew", "siew yoke", "roast meat"],
    "seafood": ["seafood", "prawn", "udang", "crab", "fish", "mackerel", "oyster"],
    "bread": ["kompia", "bread", "toast", "zhen dong bing", "zen don bin", "pastries",
              "banh mi", "croissant", "burger"],
    "sweet": ["dessert", "cake", "cendol", "gelato", "ice desserts", "waffle", "cheesecake",
              "pancake", "red bean", "abc special", "brown sugar"],
    "drinks": ["coffee", "kopi", "tea", "drinks", "juice", "soya milk", "soy milk",
               "cocktail", "latte", "sugarcane", "air bandung", "boba", "limau"],
    "coffee": ["coffee", "kopi", "latte"],
    "tea": ["tea", "milk tea"],
    "bubble tea": ["bubble", "boba"],
    "grill": ["bbq", "grill", "satay", "yakitori", "skewer"],
    "vegetarian": ["vegetarian", "vegan"],
    "snack": ["snack", "rojak", "half-moon cake", "oyster cake", "fries", "kompia"],
    "buffet": ["buffet"],
    "pasta": ["pasta", "spaghetti", "carbonara"],
}

# tags every place in a category gets
CATEGORY_TAGS = {
    "Noodles": ["noodles", "local"],
    "Kopitiam & Breakfast": ["kopitiam", "coffee shop", "drinks", "tea", "local"],
    "Chinese & Foochow": ["chinese", "family", "group"],
    "Seafood": ["seafood", "family", "group"],
    "Malay": ["malay", "local"],
    "Mamak & Indian": ["mamak", "indian"],
    "Sarawak & Dayak": ["sarawak", "dayak", "local"],
    "Western": ["western"],
    "Cafe": ["cafe", "hangout", "drinks"],
    "Dessert": ["sweet", "dessert"],
    "Drinks": ["drinks", "hangout"],
    "Bakery": ["bakery", "bread", "snack"],
    "Japanese": ["japanese"],
    "Korean": ["korean"],
    "Steamboat & BBQ": ["steamboat", "group", "family", "soup"],
    "Hawker & Food Court": ["hawker", "variety", "local"],
    "Fast Food": ["fast food", "quick"],
    "Vegetarian": ["vegetarian"],
    "Other Asian": ["asian"],
    "Other / Mixed": [],
}


def make_keywords(place):
    """Return the tags for one place, as 'tag; tag; tag'."""
    text = f"{place['name']} {place['dishes']}".lower()
    tags = list(CATEGORY_TAGS.get(place["category"], []))
    for tag, words in TAG_RULES.items():
        # \b = start of a word, so "tea" matches "tea latte" but not "steamboat"
        if any(re.search(r"\b" + re.escape(word), text) for word in words):
            tags.append(tag)
    if place["meal_times"] and "supper" in place["meal_times"]:
        tags.append("late night")
    # remove duplicates but keep the order
    return "; ".join(dict.fromkeys(tags))


def main():
    with open(DATA_FILE, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames
        places = list(reader)

    for place in places:
        place["keywords"] = make_keywords(place)

    # utf-8-sig so Excel still shows Chinese names correctly
    with open(DATA_FILE, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, lineterminator="\r\n")
        writer.writeheader()
        writer.writerows(places)

    print(f"Updated keywords for {len(places)} places in {DATA_FILE.name}")
    for place in places[:3]:
        print(f"  {place['name']}: {place['keywords']}")


if __name__ == "__main__":
    main()
