"""
local_words.py
--------------
All the words the search understands. Edit THIS file to teach it new words.

SYNONYMS
    If the user's message CONTAINS the word on the left,
    we also search food.csv for the words on the right.
    The words on the right must appear somewhere in food.csv
    (name, category, area, address, dishes or meal_times).

    Example:  "kam pua": ["kampua"],
    -> someone types "kam pua" and we search for "kampua"

STOP_WORDS
    Words we ignore because they don't help the search ("lah", "bro", "makan").

Foochow and Hokkien spelling is different for everyone.
If your users spell a word another way, just add one more line.
"""

# Words that switch on a filter automatically
HALAL_WORDS = ["halal", "muslim", "清真"]
CHEAP_WORDS = ["cheap", "murah", "budget", "jimat", "affordable", "便宜", "平价"]


STOP_WORDS = {
    # English
    "the", "and", "for", "you", "can", "any", "some", "want", "need", "like",
    "near", "nearby", "good", "best", "nice", "place", "places", "food", "foods",
    "eat", "eating", "where", "what", "which", "recommend", "please", "sibu",
    "with", "have", "there", "today", "tonight", "now", "something", "got",
    "also", "restaurant", "restaurants", "shop", "one", "try", "get", "around",
    "looking", "find", "give", "tell", "about", "from", "that", "this", "more",
    "very", "really", "suggest", "should", "would", "could", "let", "lets",
    "how", "much", "are", "not", "but", "know", "going", "hungry", "options", "after",
    # Malay
    "makan", "kedai", "tempat", "yang", "dan", "nak", "mau", "mahu", "boleh",
    "ada", "sedap", "lah", "mana", "apa", "saya", "kami", "untuk", "dekat",
    "cari", "sini", "situ", "sangat", "banyak", "macam", "mcm", "tak", "jom",
    "dah", "lagi", "pun", "kah", "kan", "jer", "sikit", "tapau", "dengan", "buka",
    # Sarawak Malay
    "kamek", "kitak", "maok", "sitok", "nang", "bah", "nyaman",
    # Manglish fillers
    "bro", "sis", "boss", "leh", "lor", "meh", "liao", "wan", "wanna", "gonna",
    "aiyo", "alamak", "hah", "eh",
    # Hokkien fillers (I, eat, no, want, delicious...)
    "gua", "jiak", "chiak", "boh", "beh", "mai", "hor", "pai", "kiam",
    # Foochow fillers (I, eat...)
    "nguai", "siah", "siak",
    # Their meaning comes from SYNONYMS instead, so don't search the raw word
    "malam", "pagi", "lepak", "minum", "chill", "hangout", "manis",
    # Handled as filters (see HALAL_WORDS / CHEAP_WORDS)
    "halal", "muslim", "cheap", "murah", "budget", "jimat", "affordable",
}


SYNONYMS = {
    # ---------------- Meal times ----------------
    "breakfast": ["breakfast"], "sarapan": ["breakfast"], "pagi": ["breakfast"],
    "morning": ["breakfast"], "早餐": ["breakfast"], "早上": ["breakfast"],
    "lunch": ["lunch"], "tengah hari": ["lunch"], "午餐": ["lunch"],
    "dinner": ["dinner"], "malam": ["dinner", "supper"], "晚餐": ["dinner"],
    "supper": ["supper"], "midnight": ["supper"], "宵夜": ["supper"],
    "siew yeh": ["supper"], "siu yeh": ["supper"],

    # ---------------- Dishes: English / Malay / Mandarin ----------------
    # Many of these point at a tag from generate_keywords.py (noodles, rice,
    # spicy, seafood...). One idea = one search word, so nothing counts twice.
    "noodle": ["noodles"], "mee": ["noodles"], "面": ["noodles"],
    "laksa": ["laksa"],
    "rice": ["rice"], "nasi": ["rice"], "饭": ["rice"],
    "chicken rice": ["chicken rice"], "nasi ayam": ["chicken rice"], "鸡饭": ["chicken rice"],
    "chicken": ["chicken"], "ayam": ["chicken"], "鸡": ["chicken"],
    "beef": ["beef"], "daging": ["beef"], "lembu": ["beef"], "sapi": ["beef"], "牛": ["beef"],
    "kambing": ["lamb"], "lamb": ["lamb"],
    "seafood": ["seafood"], "makanan laut": ["seafood"], "海鲜": ["seafood"],
    "fish": ["fish"], "ikan": ["fish"], "鱼": ["fish"],
    "prawn": ["prawn"], "udang": ["prawn"], "虾": ["prawn"],
    "crab": ["crab"], "ketam": ["crab"], "螃蟹": ["crab"],
    "spicy": ["spicy"], "pedas": ["spicy"], "辣": ["spicy"],
    "porridge": ["porridge"], "bubur": ["porridge"], "粥": ["porridge"],
    "coffee": ["coffee"], "kopi": ["coffee", "kopitiam"], "咖啡": ["coffee"],
    "lepak": ["hangout"], "chill": ["hangout"], "hangout": ["hangout"],
    "下午茶": ["hangout", "sweet"],
    "dessert": ["dessert", "sweet"], "pencuci mulut": ["dessert", "sweet"],
    "manis": ["sweet"], "甜": ["sweet"],
    "bakery": ["bakery", "bread"], "bread": ["bread"], "面包": ["bread"],
    "pizza": ["pizza"], "burger": ["burger"], "pasta": ["pasta"],

    # ---------------- Drinks / air / 饮料 ----------------
    "drink": ["drinks"], "minum": ["drinks"], "minuman": ["drinks"], "air": ["drinks"],
    "water": ["drinks"], "喝": ["drinks"], "饮料": ["drinks"], "饮品": ["drinks"],
    "peng": ["drinks"],  # Hokkien "iced", e.g. teh peng
    "tea": ["tea", "drinks"], "茶": ["tea", "drinks"],
    "teh": ["kopitiam", "tea", "drinks"],  # teh c / teh o / teh peng = kopitiam drinks
    "milk tea": ["milk tea"], "奶茶": ["milk tea", "bubble tea"],
    "bubble": ["bubble tea"], "boba": ["bubble tea", "boba"], "珍珠": ["bubble tea"],
    "juice": ["juice", "drinks"], "jus": ["juice", "drinks"], "果汁": ["juice", "drinks"],
    "sugarcane": ["sugarcane"], "tebu": ["sugarcane"], "甘蔗": ["sugarcane"],
    "bandung": ["air bandung"], "limau": ["limau"],
    "latte": ["latte", "coffee"], "cocktail": ["cocktail"],
    "soya": ["soya milk", "soy milk"], "soy milk": ["soya milk", "soy milk"],
    "豆浆": ["soya milk", "soy milk"],
    "ramadan": ["ramadan"], "puasa": ["ramadan"], "bazaar": ["ramadan"],

    # ---------------- General tags (filled in by generate_keywords.py) ----------------
    "soup": ["soup"], "sup": ["soup"], "kuah": ["soup"], "汤": ["soup"],
    "th'ng": ["soup"], "tng": ["soup"],
    "sweet": ["sweet", "dessert"],
    "pork": ["pork"], "babi": ["pork"], "猪": ["pork"],
    "group": ["group"], "friends": ["group"], "kawan": ["group"], "ramai": ["group"],
    "gathering": ["group"], "朋友": ["group"],
    "family": ["family", "group"], "keluarga": ["family", "group"], "家人": ["family"],
    "quick": ["quick", "fast food"], "fast": ["quick", "fast food"], "cepat": ["quick"],
    "snack": ["snack"], "makanan ringan": ["snack"], "小吃": ["snack"],
    "late night": ["late night", "supper"], "lewat malam": ["late night", "supper"],
    "tengah malam": ["late night", "supper"],
    "local": ["local"], "tempatan": ["local"],
    "buffet": ["buffet"],
    "grill": ["grill", "bbq"], "panggang": ["grill"], "烧烤": ["grill", "bbq"],
    "satay": ["satay"],

    # ---------------- Cuisines ----------------
    "japanese": ["japanese"], "sushi": ["sushi"], "日本": ["japanese"],
    "korean": ["korean"], "korea": ["korean"], "韩国": ["korean"],
    "western": ["western"], "barat": ["western"], "西餐": ["western"],
    "vegetarian": ["vegetarian"], "vegan": ["vegetarian"], "素": ["vegetarian"],
    "steamboat": ["steamboat"], "hotpot": ["steamboat"], "火锅": ["steamboat"],
    "bbq": ["grill"],
    "dayak": ["dayak"], "iban": ["dayak"],
    "malay": ["malay"], "melayu": ["malay"],
    "indian": ["indian", "mamak"], "mamak": ["mamak"],
    "chinese": ["chinese"], "cina": ["chinese"],
    "fast food": ["fast food"],

    # ---------------- Foochow / 福州话 ----------------
    "foochow": ["foochow"], "hokchiu": ["foochow"], "hockchew": ["foochow"],
    "fuzhou": ["foochow"], "福州": ["foochow"],
    # kampua 干盘面
    "kampua": ["kampua"], "kam pua": ["kampua"], "kampuar": ["kampua"], "kampoa": ["kampua"],
    "干盘": ["kampua"], "干面": ["kampua", "kolo"], "dry noodle": ["kampua", "kolo"],
    # kompia 光饼
    "kompia": ["kompia"], "kom pia": ["kompia"], "kong piang": ["kompia"], "光饼": ["kompia"],
    # zhen dong bing 征东饼
    "zhen dong bing": ["zhen dong bing"], "zen don bin": ["zhen dong bing", "zen don bin"],
    "征东饼": ["zhen dong bing"],
    # pian sip 扁食 (Foochow wonton)
    "pian sip": ["pian sip"], "pian nik": ["pian sip"], "扁食": ["pian sip"],
    "wonton": ["yun tun", "wonton", "pian sip"], "wantan": ["yun tun", "wonton", "pian sip"],
    "yun tun": ["yun tun", "wonton"], "云吞": ["yun tun", "wonton", "pian sip"],
    # hung ngang 粉干 (rice vermicelli)
    "hung ngang": ["hung ngang"], "粉干": ["hung ngang"],
    # Foochow red wine (lees) 红糟 / 红酒
    "red wine": ["red wine"], "ang zao": ["red wine"], "ang chao": ["red wine"],
    "红糟": ["red wine"], "红酒": ["red wine"],
    # zao cai 糟菜 (fermented vegetable)
    "zao cai": ["zao cai"], "chao chai": ["zao cai"], "糟菜": ["zao cai"],
    # long life noodles 长寿面
    "long life": ["long life noodles", "mee sua"], "长寿面": ["long life noodles", "mee sua"],

    # ---------------- Hokkien / 福建话 ----------------
    "ang chiu": ["red wine"],
    "mee sua": ["mee sua"], "misua": ["mee sua"], "面线": ["mee sua"],
    "kway teow": ["kway teow", "kuey teow"], "kuey teow": ["kway teow", "kuey teow"],
    "koay teow": ["kway teow", "kuey teow"], "粿条": ["kway teow", "kuey teow"],
    "ckt": ["kway teow", "kuey teow"],
    "char mee": ["fried noodles"], "炒面": ["fried noodles"],
    "bihun": ["bihun"], "bee hoon": ["bihun"], "米粉": ["bihun"],
    "char siew": ["char siew"], "char siu": ["char siew"], "char sio": ["char siew"],
    "叉烧": ["char siew"],
    "siew yoke": ["siew yoke", "roast pork"], "sio bak": ["siew yoke", "roast pork", "roast meat"],
    "烧肉": ["siew yoke", "roast pork", "roast meat"],
    "bak chor": ["minced meat"], "肉碎": ["minced meat"], "肉燥": ["minced meat"],
    "lor mee": ["lor mee"], "卤面": ["lor mee"],
    "pan mee": ["pan mee"], "ban mian": ["pan mee"], "板面": ["pan mee"],
    "hae mee": ["prawn mee", "mee udang"], "har mee": ["prawn mee", "mee udang"],
    "heh mee": ["prawn mee", "mee udang"], "虾面": ["prawn mee", "mee udang"],
    "fish ball": ["fish ball"], "hu wan": ["fish ball"], "鱼丸": ["fish ball"],
    "kay png": ["chicken rice"], "ke png": ["chicken rice"], "kuay png": ["chicken rice"],
    "hai sian": ["seafood"],
    "muay": ["porridge"], "糜": ["porridge"],
    "kopi o": ["kopi"], "kopi-o": ["kopi"], "kopi c": ["kopi"], "kopi peng": ["kopi"],
    "teh peng": ["drinks"], "teh tarik": ["drinks"],
    "kopitiam": ["kopitiam"], "咖啡店": ["kopitiam"], "茶室": ["kopitiam", "cafe"],
    "jiak chai": ["vegetarian"], "chai png": ["vegetarian"], "斋": ["vegetarian"],
    "素食": ["vegetarian"],
    "tong sui": ["dessert"], "糖水": ["dessert"],

    # ---------------- Places ----------------
    "town square": ["town square"],
    "town": ["town centre"], "downtown": ["town centre"], "bandar": ["town centre"],
    "市区": ["town centre"],
    "night market": ["night market"], "pasar malam": ["night market"], "夜市": ["night market"],
    "central market": ["central market"], "pasar besar": ["central market"],
    "sibu jaya": ["sibu jaya"],
}
