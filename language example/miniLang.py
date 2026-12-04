# How to run it in a terminal:
# python3 miniLang.py song.txt

import sys
from miniLang_sounds.sounds import high_beep, low_beep, pause, play_song

program = open(sys.argv[1]).read()

for letter in program:
    if letter == "A":
        high_beep()
    elif letter == "B":
        low_beep()
    elif letter == " ":
        pause()

play_song()
