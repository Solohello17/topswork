"""Help-desk chatbot for the Spandan college fest (standard library only)."""

# romanised Hindi / Gujarati word -> English word
DICTIONARY = {
    "kab": "when", "kyare": "when", "kyaare": "when",
    "kitna": "how much", "kitne": "how much", "ketla": "how much", "ketlu": "how much",
    "kimat": "price", "kimmat": "price", "bhav": "price", "daam": "price", "paisa": "price",
    "tikit": "ticket", "ticket": "ticket", "pass": "ticket",
    "kahan": "where", "kaha": "where", "kya": "what", "kyan": "where", "kyaan": "where",
    "jagah": "venue", "sthal": "venue", "jagya": "venue",
    "samay": "time", "vakht": "time", "baje": "time", "time": "time",
    "shuru": "start", "chalu": "start", "sharu": "start",
    "nondhani": "registration", "panjikaran": "registration", "registration": "registration",
    "bharna": "register", "bharvu": "register", "karu": "do", "kaise": "how", "kem": "how",
    "hai": "is", "che": "is", "hoga": "will", "thase": "will", "ma": "in", "mein": "in",
    "ka": "of", "nu": "of", "ki": "of", "mate": "for", "ke": "of",
}

INTENTS = [  # checked in this order; first intent with a keyword hit wins
    ("venue",        {"where", "venue", "location", "address", "place"}),
    ("timing",       {"when", "time", "start", "schedule", "begin", "date"}),
    ("ticket price", {"price", "cost", "ticket", "fee", "much", "charge"}),
    ("registration", {"register", "registration", "signup", "enrol", "enroll", "form"}),
]

REPLIES = {
    "timing": "Spandan runs 9 AM to 9 PM from Thursday to Saturday. The opening ceremony is at 10 AM on Thursday.",
    "ticket price": "A day pass is Rs 150 and the 3-day pass is Rs 350. Students of our college enter free with an ID card.",
    "venue": "The fest is held on the main college campus, Navrangpura. Enter through Gate 2 near the auditorium.",
    "registration": "Register at the desk near the main gate or on the college website. Bring your college ID card.",
    "unknown": "Sorry, I did not understand. You can ask me about timing, ticket price, venue or registration.",
}


def translate(question):
    words = question.lower().replace("?", " ").replace(",", " ").replace(".", " ").replace("!", " ").split()
    return " ".join(DICTIONARY.get(w, w) for w in words)


def detect_intent(english):
    words = set(english.split())
    for intent, keywords in INTENTS:
        if words & keywords:
            return intent
    return "unknown"


def reply(question):
    english = translate(question)
    intent = detect_intent(english)
    return english, intent, REPLIES[intent]


TEST_QUESTIONS = [
    "Fest kab shuru hoga?",                      # Hindi: when will the fest start
    "Ticket ketla ma che?",                      # Gujarati: how much is the ticket
    "Fest kahan hai?",                           # Hindi: where is the fest
    "Registration kaise karu?",                  # Hindi: how do I register
    "Nondhani mate form kya che?",               # Gujarati: what is the form for registration
    "Entry ki kimat kitna hai?",                 # Hindi: what is the entry price
    "What time does the fest start?",            # English
    "Is there parking space for cars?",          # English, unknown intent
]

if __name__ == "__main__":
    lines = []
    for q in TEST_QUESTIONS:
        english, intent, answer = reply(q)
        block = f"Q: {q}\n   translated: {english}\n   intent: {intent}\nA: {answer}\n"
        print(block)
        lines.append(block)
    with open("fest_bot_log.txt", "w", encoding="utf-8") as f:
        f.write("Spandan fest help-desk bot - test log\n" + "=" * 40 + "\n\n" + "\n".join(lines))
    print(f"{len(TEST_QUESTIONS)} questions logged to fest_bot_log.txt")
