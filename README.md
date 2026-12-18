# Two-Player Reaction Time Game (Raspberry Pi Pico H)

A two-player reaction time game on a Raspberry Pi Pico H, written in MicroPython. I built it on a breadboard first, then designed a custom 2-layer PCB for it in KiCad.

![Breadboard build](images/breadboard.jpg)

## How it plays

1. Press the start button. The blue LED lights and the buzzer beeps three times ("take your mark").
2. The amber LED lights for a random 1 to 5 seconds ("set"). Pressing early is a false start, and the round goes to the other player.
3. The green LED and a tone mean go. The first player to press wins, their LED lights up, and both times print in milliseconds.
4. The game keeps track of rounds, wins and each player's personal best, and plays a short fanfare after each round.

## The timing bug

At first the reaction times were coming out around 400 ms, when the average human reaction time is about 200 ms. The start tone was being played with a blocking sleep, so the timer didn't start until the tone finished. I rewrote the timing so the tone and the timer start together, and the tone is turned off from inside the timing loop after 200 ms.

## Wiring

| Pico pin | Part |
|---|---|
| GP11 | Start button (pull-up) |
| GP9 | Player 1 button (pull-up) |
| GP10 | Player 2 button (pull-up) |
| GP13 | Blue LED (Player 1 / "take your mark") |
| GP14 | Amber LED (Player 2 / "set") |
| GP15 | Green LED ("go") |
| GP12 | Piezo buzzer (PWM) |

## PCB

- 2-layer board, 77 x 85 mm, 17 parts, ground pour, 0 DRC errors (KiCad)
- The PCB design adds a 2N3904 transistor to drive the buzzer
- Boards fabricated by JLCPCB and hand-soldered; bring-up and testing are next

## Files

- `src/main.py` - the game (copy to the Pico as `main.py`)
- `hardware/` - KiCad project (schematic and board)
- `hardware/gerbers/` - fabrication files sent to JLCPCB
