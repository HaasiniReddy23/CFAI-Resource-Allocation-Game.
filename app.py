from flask import Flask, render_template, jsonify, request
from game_logic import GameState, get_best_move

app = Flask(__name__)

# Global variable to hold the game state while it runs
current_game = None

@app.route('/')
def index():
    """Loads the actual HTML webpage."""
    return render_template('index.html')

@app.route('/start', methods=['POST'])
def start_game():
    """Starts a new game and sends the initial board to the website."""
    global current_game
    # A slightly longer board for the UI demo
    resources = [4, 2, 9, 5, 1, 8]
    current_game = GameState(resources)
    return jsonify(get_state_dict(current_game))

@app.route('/play', methods=['POST'])
def play_turn():
    """Handles your click, then instantly triggers the AI's Minimax move."""
    global current_game
    data = request.json
    side = data.get('side') 
    
    if current_game is None or current_game.is_terminal():
        return jsonify({"error": "Game over"}), 400

    # 1. Process Human Turn
    moves = current_game.get_possible_moves()
    if side == 'left':
        current_game = moves[0]
    elif side == 'right':
        # If there's only 1 item left, taking right is the same as taking left
        current_game = moves[1] if len(moves) > 1 else moves[0]
        
    # 2. Process AI Turn (if the game isn't over yet)
    if not current_game.is_terminal():
        # The AI uses your algorithm to look 4 moves deep
        current_game = get_best_move(current_game, depth=4)
        
    return jsonify(get_state_dict(current_game))

def get_state_dict(state):
    """Formats Python data so the webpage can read it."""
    return {
        "resources": state.resources,
        "max_score": state.max_score, 
        "min_score": state.min_score, 
        "is_terminal": state.is_terminal()
    }

if __name__ == '__main__':
    app.run(debug=True)