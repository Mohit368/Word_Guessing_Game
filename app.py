import random
import os

from flask import Flask, render_template, request, session, redirect, url_for
from dotenv import load_dotenv
import google.generativeai as genai

# -----------------------------
# Gemini AI Configuration
# -----------------------------
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("❌ GEMINI_API_KEY not found!")
else:
    print("✅ Gemini API Loaded Successfully")

genai.configure(api_key=API_KEY)
# for m in genai.list_models():
#     if "generateContent" in m.supported_generation_methods:
#         print(m.name)

model = genai.GenerativeModel("gemini-flash-latest")

# -----------------------------
# Flask App
# -----------------------------
app = Flask(__name__)
app.secret_key = "super-secret-key-change-this"

# -----------------------------
# Categories
# -----------------------------
CATEGORIES = {
    "vehicle": [
        "van","taxi","ambulance","bike","car","cycle",
        "ship","helicopter","aeroplane"
    ],

    "animal": [
        "sheep","elephant","bear","deer","rabbit",
        "cat","monkey","lion","zebra","tiger","wolf","dog"
    ],

    "vegetable": [
        "carrot","ladyfinger","potato","onion","tomato",
        "ginger","garlic","cauliflower","mushroom",
        "peas","brinjal","capsicum"
    ],

    "flower": [
        "rose","marigold","daisy","sunflower","tulip",
        "dahlia","jasmine","iris","daffodil",
        "peony","camellia","lily"
    ],

    "month": [
        "january","february","march","april","may",
        "june","july","august","september",
        "october","november","december"
    ],

    "color": [
        "purple","red","blue","pink","violet","green",
        "white","black","orange","silver",
        "yellow","maroon"
    ]
}

# -----------------------------
# AI Function
# -----------------------------
def get_ai_information(word):
    prompt = f"Tell me about {word} in simple English."

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        print("Gemini Error:", e)   # Print the real error in the terminal
        return f"AI Error: {e}"

# -----------------------------
# Start New Game
# -----------------------------
def start_new_game():

    category = random.choice(list(CATEGORIES.keys()))
    word = random.choice(CATEGORIES[category])

    session["word"] = word
    session["hint"] = f"It is a {category}"
    session["user_guesses"] = []
    session["chances"] = 5
    session["game_over"] = False
    session["won"] = False

# -----------------------------
# Home
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def index():

    if "word" not in session:
        start_new_game()

    message = ""
    ai_info = ""

    if request.method == "POST":

        action = request.form.get("action")

        # Restart Game
        if action == "restart":
            start_new_game()
            return redirect(url_for("index"))

        # Guess Letter
        if action == "guess" and not session["game_over"]:

            guess = request.form.get("guess", "").lower().strip()

            if len(guess) == 1 and guess.isalpha():

                guesses = session["user_guesses"]

                if guess in guesses:

                    message = f"You already guessed '{guess}'."

                else:

                    guesses.append(guess)
                    session["user_guesses"] = guesses

                    if guess not in session["word"]:

                        session["chances"] -= 1

                        message = f"❌ '{guess}' is incorrect."

                    else:

                        message = f"✅ '{guess}' is correct."

            else:

                message = "Enter one alphabet."

    word = session["word"]

    guesses = session["user_guesses"]

    won = all(letter in guesses for letter in word)

    if won:

        session["won"] = True
        session["game_over"] = True

        message = f"🎉 Congratulations! You guessed '{word}'."

        print("Generating AI Information...")

        ai_info = get_ai_information(word)

    elif session["chances"] <= 0:

        session["game_over"] = True

        message = f"❌ Game Over! The word was '{word}'."

    display_word = [
        letter if letter in guesses else "_"
        for letter in word
    ]

    return render_template(
        "index.html",
        hint=session["hint"],
        display_word=display_word,
        user_guesses=guesses,
        chances=session["chances"],
        message=message,
        game_over=session["game_over"],
        won=session["won"],
        ai_info=ai_info
    )

# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)