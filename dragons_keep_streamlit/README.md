# Dragon's Keep Trivia (Streamlit)

Playable Python/Streamlit implementation of your board trivia game using:

- `board.png` as the game board display
- `questions_streamlit.csv` for all trivia questions/difficulty decks
- full core mechanics from your rules (including Chancla)

## Run

From the workspace root (`DragonsKeep`):

```powershell
pip install -r .\dragons_keep_streamlit\requirements.txt
streamlit run .\dragons_keep_streamlit\app.py
```

## Implemented mechanics

- Green/Blue/Red path choice per player
- Base turn: answer path question, move +1 on correct, +2 coins on correct
- Coin Space: choose `+5 coins` or `+1 shield` (max 2 shields)
- Bridge Space: pay 2 coins or answer hard question (miss = lose 2 coins)
- Challenge Space: optional one-level-higher question for +2 extra coins
- Alliance Space: choose player, both answer own-deck question, both-correct gives +2 each
- Steal Tokens, Shields, and Chancla outcomes
- Streak bonus at 5 correct in a row (choose steal token or shield, max 2)
- Dragon's Keep win options: pay 6 coins or final hard question
