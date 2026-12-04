import time

DURATION = 5

n = 0
end = time.perf_counter() + DURATION

while time.perf_counter() < end:
    n += 1

print(f"Python counted to {n:,} in {DURATION} seconds")
