class GameState:
    def __init__(self, resources, max_score=0, min_score=0, is_max_turn=True):
        self.resources = resources      
        self.max_score = max_score      
        self.min_score = min_score      
        self.is_max_turn = is_max_turn  

    def is_terminal(self):
        """Check if the game is over (no resources left)."""
        return len(self.resources) == 0

    def get_possible_moves(self):
        """Return the possible next states based on the current rules."""
        moves = []
        if self.is_terminal():
            return moves

        left_val = self.resources[0]
        left_rem = self.resources[1:]
        
        right_val = self.resources[-1]
        right_rem = self.resources[:-1]

        if self.is_max_turn:
            moves.append(GameState(left_rem, self.max_score + left_val, self.min_score, False))
            if len(self.resources) > 1: 
                moves.append(GameState(right_rem, self.max_score + right_val, self.min_score, False))
        else:
            moves.append(GameState(left_rem, self.max_score, self.min_score + left_val, True))
            if len(self.resources) > 1:
                moves.append(GameState(right_rem, self.max_score, self.min_score + right_val, True))

        return moves

    def evaluate(self):
        """Returns the advantage of the Maximizer over the Minimizer."""
        return self.max_score - self.min_score


def minimax_alpha_beta(state, depth, alpha, beta, is_maximizing):
    """The core adversarial search algorithm with pruning."""
    if depth == 0 or state.is_terminal():
        return state.evaluate()

    if is_maximizing:
        max_eval = float('-inf')
        for move in state.get_possible_moves():
            eval = minimax_alpha_beta(move, depth - 1, alpha, beta, False)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break 
        return max_eval
    else:
        min_eval = float('inf')
        for move in state.get_possible_moves():
            eval = minimax_alpha_beta(move, depth - 1, alpha, beta, True)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break 
        return min_eval

def get_best_move(state, depth):
    """Uses the minimax algorithm to pick the single best next move."""
    best_move = None
    
    if state.is_max_turn:
        best_val = float('-inf')
        for move in state.get_possible_moves():
            move_val = minimax_alpha_beta(move, depth - 1, float('-inf'), float('inf'), False)
            if move_val > best_val:
                best_val = move_val
                best_move = move
    else:
        best_val = float('inf')
        for move in state.get_possible_moves():
            move_val = minimax_alpha_beta(move, depth - 1, float('-inf'), float('inf'), True)
            if move_val < best_val:
                best_val = move_val
                best_move = move
                
    return best_move

# --- Testing the logic ---
if __name__ == "__main__":
    # 1. Setup the initial board
    initial_board = [4, 2, 9, 5]
    current_game = GameState(initial_board)
    print(f"Starting Board: {current_game.resources}\n")

    # 2. Ask the AI to find the best move for Player 1 (Maximizer)
    # It will look 3 turns ahead
    best_next_state = get_best_move(current_game, depth=3)
    
    # 3. Print the result
    print(f"AI chose to take the number: {sum(initial_board) - sum(best_next_state.resources)}")
    print(f"Remaining board after AI's turn: {best_next_state.resources}")
    print(f"Player 1 Score: {best_next_state.max_score}")
    print(f"Player 2 Score: {best_next_state.min_score}")