#Competitive Resource Allocation Game

A web-based simulation of competitive resource allocation, developed as a semester project for Computational Foundations for AI (CFAI). 

This project implements fundamental adversarial search strategies to model decision-making and bounded rationality between two competing agents.

## Core Logic & Algorithms
The "brain" of the AI is built entirely in Python, utilizing:
* **Minimax Algorithm:** Simulates the turn-based adversarial environment (Maximizer vs. Minimizer).
* **Alpha-Beta Pruning:** Optimizes the search tree by eliminating branches that do not need to be evaluated, significantly improving decision speed.
* **Bounded Rationality:** The agent operates with a strict depth limit (looking 4 turns ahead) to simulate realistic computational constraints.

## Tech Stack
* **Backend Engine:** Pure Python (`game_logic.py`)
* **Web Bridge:** Flask (`app.py`)
* **Frontend UI:** HTML5, CSS3, JavaScript (Vanilla)

## How to Run Locally

1. **Prerequisites:** Ensure Python is installed on your system.
2. **Install Dependencies:** Open your terminal in the project directory and install Flask: pip install flask
3. **Start the server:** Run the application script: python app.py
4. **Play:** Open the provided local URL (typically http://127.0.0.1:5000) in any modern web browser to interact with the game.
