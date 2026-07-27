import random
from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
# Flask requires a secret key to sign session cookies securely
app.secret_key = 'super-secret-key-change-this'

# Word Lists
CATEGORIES = {
    'vehicle': ['van','taxi','ambulance','bike','car','cycle','ship','helicopter','aeroplane'],
    'animal': ['sheep','elephant','bear','deer','rabbit','cat','monkey','lion','zebra','tiger','wolf','dog'],
    'vegetable': ['carrot','ladyfinger','potato','onion','tomato','ginger','garlic','cauliflower','mushroom','peas','brinjal','capsicum'],
    'flower': ['rose','marigold','daisy','sunflower','tulip','dahlia','jasmine','iris','daffodil','peony','camellia','lily'],
    'month': ['january','february','march','april','may','june','july','august','september','october','november','december'],
    'color': ['purple','red','blue','pink','violet','green','white','black','orange','silver','yellow','maroon']
}

def start_new_game():
    category_name = random.choice(list(CATEGORIES.keys()))
    word = random.choice(CATEGORIES[category_name])
    
    session['word'] = word
    session['hint'] = f"It is a {category_name}"
    session['user_guesses'] = []
    session['chances'] = 5
    session['game_over'] = False
    session['won'] = False

@app.route('/', methods=['GET', 'POST'])
def index():
    # Initialize game if not already running
    if 'word' not in session:
        start_new_game()

    message = ""
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'restart':
            start_new_game()
            return redirect(url_for('index'))
            
        elif action == 'guess' and not session.get('game_over', False):
            guess = request.form.get('guess', '').lower().strip()
            
            if guess and len(guess) == 1 and guess.isalpha():
                user_guesses = session.get('user_guesses', [])
                
                if guess in user_guesses:
                    message = f"You already guessed '{guess}'!"
                else:
                    user_guesses.append(guess)
                    session['user_guesses'] = user_guesses
                    
                    # Deduct a chance if wrong
                    if guess not in session['word']:
                        session['chances'] -= 1
                        message = f"Wrong guess! '{guess}' is not in the word."
                    else:
                        message = f"Good guess! '{guess}' is in the word."
            else:
                message = "Please enter a single valid letter."

    # Check win/loss condition
    word = session['word']
    user_guesses = session.get('user_guesses', [])
    
    # Check if all letters have been guessed
    won = all(letter in user_guesses for letter in word)
    
    if won:
        session['won'] = True
        session['game_over'] = True
        message = f"🎉 Congrats! You won! The word was '{word}'."
    elif session['chances'] <= 0:
        session['game_over'] = True
        message = f"❌ Game Over! You ran out of chances. The word was '{word}'."

    # Build display word (e.g., "c a _ r o _")
    display_word = [letter if letter in user_guesses else '_' for letter in word]

    return render_template(
        'index.html',
        hint=session['hint'],
        display_word=display_word,
        user_guesses=session.get('user_guesses', []),
        chances=session['chances'],
        game_over=session.get('game_over', False),
        won=session.get('won', False),
        message=message
    )

if __name__ == '__main__':
    app.run(debug=True)