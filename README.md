# Tiny checkers engine

An 8x8 English draughts engine in one file, `main.py` (4,096 bytes max,
Python 3.13, standard library only). It plays a whole trial through the
env: `POST /game` to get the position, `POST /move` to answer, one game
after another until the env says the trial is done.

## How it plays

- **Rules**: the board is the 32 dark squares. Men step and jump one
  square diagonally forward, kings in all four diagonal directions.
  Captures are compulsory, a jump that can go on must go on with the
  same piece, and a man reaching the far rank is crowned and the move
  ends there. Every move the env has ever validated is in this
  engine's legal set (checked against two recorded trials, 4,660
  moves, zero mismatches).
- **Search**: negamax alpha-beta with iterative deepening to a fixed
  budget of 15,000 nodes per move, never a clock, so a replay plays
  the same moves. A transposition table (Zobrist hash), killer moves
  and a history table order the moves; captures are searched first,
  then crownings, killers, history.
- **Quiescence**: past the search depth, every forced capture is
  searched on, so a leaf is never a position with a capture to make.
- **Evaluation**: a man is 100, a king 150, plus piece-square terms:
  men gain for advancing and holding the centre, kings gain for
  centralising, and men on their home rank get a small guard bonus.
  A side with no legal move is mated.
- **Determinism**: the node budget is the only limit, the hash uses a
  fixed-seed generator, and move ordering never depends on hash-seed
  order, so the same trial always plays the same game.

## The clock

About 0.3 s a move at the node budget above, well inside the env's
10 s a move, 15 s a game and 360 s a trial. A position with a single
legal move is played at once, without searching.
