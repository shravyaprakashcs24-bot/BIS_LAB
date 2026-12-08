import random

wolves = [random.uniform(-10, 10) for _ in range(5)]

for t in range(50):
    wolves.sort(key=lambda x: x*x)
    alpha, beta, delta = wolves[:3]
    a = 2 - 2*t/50

    new = []
    for x in wolves:
        positions = []
        for leader in [alpha, beta, delta]:
            A = 2*a*random.random() - a
            C = 2*random.random()
            positions.append(leader - A*abs(C*leader - x))

        new.append(sum(positions)/3)

    wolves = [max(-10, min(10, x)) for x in new]

best = min(wolves, key=lambda x: x*x)

print("Best solution:", round(best, 4))
print("Minimum value:", round(best**2, 4))
