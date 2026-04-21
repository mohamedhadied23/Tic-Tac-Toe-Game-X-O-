# Interactive Tic-Tac-Toe Game 🎮 (X-O)

A classic, interactive Tic-Tac-Toe game built with Python. This project showcases two distinct programming approaches: a standard functional implementation and an advanced Object-Oriented Programming (OOP) version featuring a "Player vs. Computer" mode with basic AI.

## 🚀 Features
- **Dynamic Gameplay:** Play the classic 3x3 grid game with smooth interactions.
- **Two Game Modes (OOP Version):**
  - 👤 **Player vs. Player:** Challenge a friend on the same screen.
  - 🤖 **Player vs. Computer:** Test your skills against a basic randomized AI opponent.
- **Real-time Score Tracking:** Keeps track of wins for both players (or the computer).
- **End Game Detection:** Automatically detects wins, losses, and ties.
- **Easy Reset:** Quick "Restart Game" button to begin a new round instantly.
- **Intuitive GUI:** Clean and friendly interface built with `Tkinter`.

## 🛠️ Built With
* [Python](https://www.python.org/) - Programming language.
* [Tkinter](https://docs.python.org/3/library/tkinter.html) - Python's standard GUI library.
* [Random](https://docs.python.org/3/library/random.html) - For the computer's moves.

## 📸 Project Workflow
Below is the logical flow of the game, explaining the decision-making process:
![Workflow](./workflow_xo.jpg)

## 🔧 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/mohamedhadied23/Tic-Tac-Toe-Game.git](https://github.com/mohamedhadied23/Tic-Tac-Toe-Game.git)
No external dependencies:
Since this project uses Python's built-in libraries (Tkinter and Random), you don't need to install anything else! Just ensure you have Python installed.

Run the application:
You can run either version:

For the standard version:

Bash
python TicTacToe_Standard.py
For the advanced OOP version (with AI):

Bash
python TicTacToe_OOP_AI.py
📝 Usage
(OOP Version) Select your preferred game mode: "Player vs. Computer" or "Player vs. Player".

Click on any empty cell in the 3x3 grid to place your mark ("X").

The game will automatically check for a winner or a tie after each move.

Click "Restart Game" at any time to start fresh.