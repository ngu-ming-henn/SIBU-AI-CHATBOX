"""
food_search.py
--------------
Finds Sibu food places that match what the user typed.
The AI never sees the whole list - only the few places this file picks.

How it works:
  1. load_places()    reads every row from food.csv
  2. find_places()    applies the filters, then gives each place a score
                      (how many of the user's keywords it matches)
                      and returns the best few
  3. places_to_text() turns those places into plain text for the AI

The words it understands live in local_words.py - edit that file to add more.

You can test it without the chat page:
    python food_search.py "cheap kampua for breakfast"
"""

import csv
import math
import random
import re
import sys
from pathlib import Path

from local_words import CHEAP_WORDS, HALAL_WORDS, STOP_WORDS, SYNONYMS

DATA_FILE = Path(__file__).parent / "food.csv"

# How many places we send to the AI each time.
# Keep it small: the model answers faster and mixes things up less.
MAX_PLACES = 6


def load_places(path=DATA_FILE):
    """Read food.csv and return a list of places (one dict per row)."""
    # utf-8-sig handles the file whether or not Excel added a BOM
    with open(path, encoding="utf-8-sig", newline="") as f:
        places = list(csv.DictReader(f))

    for place in places:
        # One lowercase string with everything we want to search in.
        place["search_text"] = " ".join([
            place["name"], place["category"], place["area"], place["address"],
            place["dishes"], place["meal_times"], place.get("keywords", ""),
        ]).lower()
    return places


def mentions(trigger, text):
    """Does the user's message contain this word?"""
    if trigger.isascii():
        # English/Malay: must be the start of a word, so "teh" doesn't match "fateh"
        return re.search(r"\b" + re.escape(trigger), text) is not None
    # Chinese has no spaces between words, so just look for it anywhere
    return trigger in text


def get_keywords(message):
    """Pick out the useful search words from the user's message."""
    text = message.lower()
    keywords = set()

    # 1. Words from local_words.SYNONYMS (this also catches Chinese).
    #    Longest first, and each match is removed from the text, so
    #    "mee sua" is not counted again as "mee", and "鸡饭" not again as "鸡".
    for trigger in sorted(SYNONYMS, key=len, reverse=True):
        if mentions(trigger, text):
            keywords.update(SYNONYMS[trigger])
            if trigger.isascii():
                text = re.sub(r"\b" + re.escape(trigger), " ", text)
            else:
                text = text.replace(trigger, " ")

    # 2. Other words the user typed (English / Malay / romanised dialect)
    for word in re.findall(r"[a-z0-9]+", text):
        if len(word) >= 3 and word not in STOP_WORDS:
            keywords.add(word)
            if word.endswith("s") and len(word) > 4:
                keywords.add(word[:-1])  # "noodles" -> also "noodle"

    return keywords


def has_word(place, keyword):
    """True if the keyword is in this place's info."""
    # \b means "start of a word", so "ice" matches "iced" but not "rice"
    return re.search(r"\b" + re.escape(keyword), place["search_text"]) is not None


def keyword_weights(keywords, places):
    """
    Rare words count more than common words.
    "red wine" (in 2 places) is a much better clue than "mee" (in 30 places).
    """
    weights = {}
    for keyword in keywords:
        found_in = sum(1 for place in places if has_word(place, keyword))
        if found_in:
            weights[keyword] = 1 + math.log(len(places) / found_in)
    return weights


def score_place(place, weights):
    """
    Score = total weight of the keywords this place matches.
    A keyword that matches the place's category counts double,
    so for "seafood" a seafood restaurant beats a shop that sells prawn mee.
    """
    category = place["category"].lower()
    score = 0
    for keyword, weight in weights.items():
        if has_word(place, keyword):
            score += weight
            # whole word only, so "kopi" doesn't get a bonus from "kopitiam"
            if re.search(r"\b" + re.escape(keyword) + r"\b", category):
                score += weight
    return score


def find_places(message, places, categories=None, halal_only=False,
                price="any", meal="any", limit=MAX_PLACES):
    """
    Return (matching_places, found_match).
    found_match is False when nothing matched the keywords and we are
    just returning some random places from the filtered list.
    """
    text = message.lower()

    # The user can also ask for halal / cheap food in the message itself.
    if any(mentions(word, text) for word in HALAL_WORDS):
        halal_only = True
    if price == "any" and any(mentions(word, text) for word in CHEAP_WORDS):
        price = "cheap"

    # Step 1: keep only places that pass every filter
    candidates = []
    for place in places:
        if categories and place["category"] not in categories:
            continue
        if halal_only and place["halal"] != "yes":
            continue
        if price != "any" and place["price_level"] != price:
            continue
        if meal != "any" and meal not in place["meal_times"]:
            continue
        candidates.append(place)

    # Shuffle so places with the same score don't always come in the same order
    random.shuffle(candidates)

    # Step 2: score each place by keywords and keep the best ones
    weights = keyword_weights(get_keywords(message), places)
    scored = []
    for place in candidates:
        score = score_place(place, weights)
        if score > 0:
            scored.append((score, place))
    scored.sort(key=lambda item: item[0], reverse=True)

    if scored:
        return [place for score, place in scored[:limit]], True

    # Step 3: nothing matched -> return a few random places from the filtered list
    return candidates[:limit], False


def places_to_text(places):
    """Turn places into short lines of text the AI can read."""
    # Spell out what each halal value means. Small models follow
    # words in the data better than rules in the instructions.
    halal_meaning = {
        "yes": "yes (listed as halal, certificate not confirmed)",
        "pork-free": "pork-free (NOT confirmed halal)",
        "no": "no (not halal)",
        "unknown": "unknown (do not call it halal)",
    }

    lines = []
    for p in places:
        halal = halal_meaning.get(p["halal"], p["halal"])
        if p["halal"] == "yes" and "certified" in p["notes"].lower():
            halal = "yes (halal certified)"
        line = (
            f"- {p['name']} | {p['category']} | Area: {p['area']} | Address: {p['address']}"
            f" | Dishes: {p['dishes']} | Meals: {p['meal_times']} | Price: {p['price_level']}"
            f" | Halal: {halal} | Hours: {p['hours'] or 'not known'}"
        )
        if p.get("keywords"):
            line += f" | Good for: {p['keywords']}"
        if p["notes"]:
            line += f" | Note: {p['notes']}"
        lines.append(line)
    return "\n".join(lines)


# Run this file directly to test the search without the chat page.
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # so Chinese names print on Windows
    question = " ".join(sys.argv[1:]) or "cheap kampua for breakfast"
    all_places = load_places()
    matches, found = find_places(question, all_places)

    print(f"{len(all_places)} places loaded")
    print(f"Question: {question}")
    print(f"Keywords: {sorted(get_keywords(question))}")
    print(f"Matched: {found}\n")
    print(places_to_text(matches))
