# Behind the scenes: how the beeps are made.
# You don't need to understand this file to use miniLang!

import math, os, wave

song = bytearray()


def beep(pitch):
    for i in range(3000):
        song.append(int(128 + 100 * math.sin(2 * math.pi * pitch * i / 22050)))
    song.extend(bytes([128] * 1000))    # tiny gap between beeps


def high_beep():
    beep(880)


def low_beep():
    beep(220)


def pause():
    beep(0)


def play_song():
    path = os.path.join(os.path.dirname(__file__), "song.wav")   # saved in this folder
    with wave.open(path, "wb") as f:
        f.setparams((1, 1, 22050, 0, "NONE", "not compressed"))
        f.writeframes(song)
    os.system(f'afplay "{path}"')
