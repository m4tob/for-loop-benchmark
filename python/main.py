import time
import random

ITERATIONS = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1200, 1400, 1600, 1800, 2000, 2200, 2400, 2600, 2800, 3000, 3250, 3500, 3750, 4000, 4250, 4500, 4750, 5000]

def benchmark(name, func):
    start = time.time()
    func()
    end = time.time()
    print(f"{name}, time: {int((end - start) * 1000)} ms")

for n in ITERATIONS:
    def loop1():
        total = 0
        for _ in range(n):
            total += random.randint(1, 100) + random.randint(1, 100)

    benchmark(f"n: {n}, loop: 1 (soma)", loop1)

    def loop2():
        with open("python_log.txt", "a") as f:
            for _ in range(n):
                result = random.randint(1, 100) + random.randint(1, 100)
                f.write(str(result) + "\n")

    benchmark(f"n: {n}, loop: 2 (i/o)", loop2)

    def loop3():
        total = 0
        for _ in range(n):
            total += random.randint(1, 100) + random.randint(1, 100)
            time.sleep(random.uniform(0.02, 0.1))

    benchmark(f"n: {n}, loop: 3 (delay)", loop3)