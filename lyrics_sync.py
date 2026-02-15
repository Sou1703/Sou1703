import subprocess
import time
import msvcrt
import os

MP3_PATH = r"d:\2. code\2. Bot\kat\site\valentine_react\public\assets\Ojos Tristes\Ojos Tristes.mp3"

print("MP3 exists:", os.path.exists(MP3_PATH))
print("▶ Opening player...")

player = subprocess.Popen(
    ["ffplay", "-nodisp", "-autoexit", MP3_PATH]
)

start = time.perf_counter()
print("🎧 Listening...")
print("SPACE = mark lyric | ESC = exit\n")

timestamps = []

while True:
    if player.poll() is not None:
        print("⚠ ffplay exited early")
        break

    if msvcrt.kbhit():
        key = msvcrt.getch()
        if key == b' ':
            t = time.perf_counter() - start
            timestamps.append(t)
            print(f"{t:.3f}")
        elif key == b'\x1b':
            break

print("\n⏹ Finished. Lyric timeline:")
for i, t in enumerate(timestamps, 1):
    print(f"{i}: {t:.3f}")
