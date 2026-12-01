# trading-card-game
Experimentation around a card game engine where cards can do almost anything.

Run the two-player terminal game from the repository root:

```shell
python src\trading-card-game\main.py
```

Each player starts with 20 Footman cards and draws five for their opening hand.
Turns alternate through Draw, Main, Battle, and End. Draw one card, play up to
one Footman, then attack with any of your Footmen that started the turn on the
board. Each can attack once, targeting the opposing player or one of their
minions. Defenders don't retaliate. Use `0` to pass when prompted.

You win when your opponent reaches zero HP or starts a turn unable to draw.
