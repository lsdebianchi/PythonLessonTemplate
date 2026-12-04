import time

TOTAL = 10_000

start = time.perf_counter()

for i in range(TOTAL):
    print(i)

elapsed = time.perf_counter() - start
print(f"Printed {TOTAL:,} numbers in {elapsed:.3f} seconds")
