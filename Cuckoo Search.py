import random

n = 5
nests = [random.uniform(-10, 10) for _ in range(n)]

for _ in range(50):
    for i in range(n):
        step = random.gauss(0, 1) / abs(random.gauss(0, 1))**(1/1.5)
        new = max(-10, min(10, nests[i] + step))

        if new**2 < nests[i]**2:
            nests[i] = new

    nests.sort(key=lambda x: x*x)

    for i in range(2):
        nests[-(i+1)] = random.uniform(-10, 10)

best = min(nests, key=lambda x: x*x)

print("Best solution:", round(best, 4))
print("Minimum value:", round(best**2, 4))
