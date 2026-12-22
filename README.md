# 🍜 Sibu Food Buddy

An AI chatbot that recommends places to **eat and drink** in Sibu, Sarawak. People can ask in English, Malay, 中文, Foochow, Hokkien, or a mix of them.
On your laptop it uses Ollama (llama3.1). When deployed, it can use Ollama Cloud.

## How to run (on your laptop)

1. Make sure Ollama is running. You should see its icon in the system tray.
2. Open a terminal in this folder:
   ```
   python -m pip install -r requirements.txt
   python -m streamlit run app.py
   ```
3. Your browser opens the chat page. Press `Ctrl + C` in the terminal to stop it.

The first question takes about a minute while the model loads onto your GPU. After that, answers take a few seconds.
To use it on your phone, open the "Network URL" shown in the terminal while on the same Wi-Fi.

## Files

| File | What it does |
|---|---|
| `food.csv` | The list: 174 food and drink places in 20 categories. Edit it in Excel. |
| `generate_keywords.py` | **Creates the `keywords` column** (tags like noodles, soup, spicy, drinks, group). Run it after editing `food.csv`. |
| `local_words.py` | **Words the search understands** (English, Malay, 中文, Foochow, Hokkien). Add new words here. |
| `food_search.py` | Finds the places that match the question. The AI never searches. |
| `app.py` | The chat page: design, buttons, place cards, filters, and the AI's instructions. |
| `.streamlit/config.toml` | Colours and app settings. |

## How it works

```
User question ──► local_words.py turns words into search words
                  ("ang zao" → red wine, "奶茶" → milk tea, "sup" → soup)
              ──► food_search.py scores every place using name, dishes, area
                  and keywords. Rare words count more, and category matches count double.
              ──► the 6 best places go to the AI, with strict rules
              ──► the AI writes a friendly answer
              ──► the page shows a card (from food.csv) for each place the AI named
```

To see what the search picks, without the AI:
```
python food_search.py "something spicy with soup"
```

## Keywords (tags)

Every place has a `keywords` column, such as `kopitiam; drinks; noodles; spicy; soup`.
You don't type these yourself. `generate_keywords.py` makes them from each place's category and dishes:

```
python generate_keywords.py
```

Run it every time you add or change places. To add a new tag, add a line to `TAG_RULES` (based on dishes) or `CATEGORY_TAGS` (based on category) in that file.

Because of these tags, general questions work: *"got soup?"*, *"something spicy"*, *"minum apa?"*, *"makan dengan keluarga ramai"* or *"quick lunch"*.

## Teach it new words

Open `local_words.py` and add a line to `SYNONYMS`. Put the word people type on the left, and the words to search for in `food.csv` (name, dishes or keywords) on the right:
```python
"kam pua": ["kampua"],
"teh tarik": ["drinks"],
```

## Editing food.csv

- One row is one place. Keep the same columns. Leave `keywords` empty; the script fills it in.
- `meal_times`: any of `breakfast;lunch;dinner;supper`
- `price_level`: `cheap` (under RM10), `moderate` (RM10–30) or `pricey` (RM30+)
- `halal`: `yes`, `pork-free`, `no` or `unknown`. Only use `yes` if you're sure. If the `notes` say "certified", the AI is allowed to say certified.
- Save it as CSV UTF-8, then run `python generate_keywords.py`.

## What users see (and don't see)

Users never see which AI model you use, and they never see technical errors. If the AI is down, they get a friendly "try again" message and the real error goes to your terminal.

To see what's happening behind the scenes on your laptop, create `.streamlit/secrets.toml` with:
```toml
DEBUG = "true"
```
This adds a **Show search details** switch and shows full error messages. Remove the line before you deploy.

## Deploying with HTTPS (Streamlit Community Cloud)

> ⚠️ **Streamlit Cloud can't run llama3.1.** Its servers have no Ollama and no GPU.
> Use **Ollama Cloud** instead. The code already supports it, so only the settings change.
> Ollama Cloud is **pay per use** (there's no free plan since late 2026), but it's cheap for a small app. Check ollama.com/pricing.

1. **Get an API key:** sign in at ollama.com and create a key at `ollama.com/settings/keys`.
2. **Test on your laptop first.** Create `.streamlit/secrets.toml`:
   ```toml
   OLLAMA_HOST = "https://ollama.com"
   OLLAMA_API_KEY = "paste-your-key-here"
   OLLAMA_MODEL = "gpt-oss:20b"
   ```
   You can also try `gemma4:31b`. To see all models, open https://ollama.com/api/tags.
   To go back to llama3.1 on your laptop, rename or delete `secrets.toml`.
3. **Push to GitHub.** `.gitignore` keeps `secrets.toml` out, so **never upload your key**.
4. Go to **share.streamlit.io**, then Create app. Choose your repo and `app.py`. Under **Advanced settings → Secrets**, paste the same lines from step 2. Then deploy.
5. You get a link like `https://your-app-name.streamlit.app` 🎉

Note: a public app uses **your** API key, so anyone with the link uses your credit.

## About the data (please read)

The places come from public websites (Tripadvisor, Yelp, Trip.com, Borneo Foodie, HungryFoody, Tealive and ZUS outlet pages, local blogs, news sites and food delivery apps), collected in December 2026.

- **The names are real, but some information is old.** A few places may have closed, moved or changed their hours. The `notes` column marks the oldest info.
- **Most `price_level` and `meal_times` values are estimated** from the type of shop. The `hours` column is only filled in when a source gave the hours.
- **Halal:** `yes` means a source listed the place as halal. Most aren't confirmed as certified, and many are `unknown`.
- `Not confirmed` in the `area` column means no source gave the location.

## Known limits (llama3.1 8B)

- It sometimes ignores the best match, or adds details that aren't in the data. Bigger models usually follow the rules better.
- The place cards always show the true information from `food.csv`, including the real halal status.
