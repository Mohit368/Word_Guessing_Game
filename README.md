# 🎯 Word Guessing Game

A web-based hangman-style word guessing game built with **Flask**, featuring AI-generated facts about each word powered by **Google Gemini**.

🔗 **[Live Demo](https://word-guessing-game-e8p0.onrender.com)** — hosted on Render (free tier — first load may take ~30–60s if the app has been idle)

## Overview

Players guess a hidden word letter by letter, guided by a category hint. On a correct guess, the app calls the Gemini API to generate a short, simple explanation of the word — turning a simple game into a mini learning experience.

## Features

- 🎮 **Classic hangman gameplay** — guess one letter at a time, 5 chances per round
- 🏷️ **6 word categories** — vehicles, animals, vegetables, flowers, months, and colors (~75 words total)
- 💡 **Hint system** — each round reveals the category to guide the player
- 🤖 **AI-powered facts** — on a correct guess, Google Gemini generates a simple explanation of the word
- 🔄 **Session-based state** — tracks guesses, remaining chances, and game status per user session
- 🔁 **Restart anytime** — start a fresh round without reloading the page

## Tech Stack

| Layer      | Technology                  |
|------------|------------------------------|
| Backend    | Python, Flask                |
| AI         | Google Generative AI (Gemini)|
| Frontend   | HTML, CSS, JavaScript (via Flask templates) |
| Config     | python-dotenv                |

## How It Works

1. A random word and category are selected from `CATEGORIES` and stored in the session.
2. The player submits single-letter guesses via a form.
3. Correct/incorrect guesses update the session state and remaining chances.
4. On a win, the app calls the Gemini API (`get_ai_information()`) to generate a short explanation of the word.
5. On loss (0 chances remaining), the word is revealed.

## Project Structure

```
Word_Guessing_Game/
├── app.py              # Flask app, game logic, Gemini integration
├── templates/           # HTML templates
├── requirements.txt     # Python dependencies
└── .gitignore
```

## Setup & Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/Mohit368/Word_Guessing_Game.git
   cd Word_Guessing_Game
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add your Gemini API key**

   Create a `.env` file in the project root:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

4. **Run the app**
   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:5000` in your browser.

## Future Enhancements

- Difficulty levels (fewer/more chances based on word length)
- Score tracking and leaderboard
- Expanded word categories

## Author

**Mohit**
B.Tech Computer Science & Engineering, Galgotias University
[GitHub](https://github.com/Mohit368)
