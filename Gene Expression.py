import random

p = [''.join(random.choices('01', k=5)) for _ in range(6)]

for _ in range(50):
    p.sort(key=lambda g: int(g, 2)**2, reverse=True)
    new = p[:2]

    while len(new) < 6:
        a, b = random.choices(p[:4], k=2)
        point = random.randint(1, 4)

        c = a[:point] + b[point:]

        if random.random() < 0.1:
            i = random.randint(0, 4)
            c = c[:i] + ('1' if c[i] == '0' else '0') + c[i+1:]

        new.append(c)

    p = new

best = max(p, key=lambda g: int(g, 2)**2)
x = int(best, 2)

print("Best gene:", best)
print("Expressed value:", x)
print("Maximum fitness:", x*x)
