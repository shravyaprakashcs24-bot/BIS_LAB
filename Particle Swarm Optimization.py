import random 
 
def fitness(x):     return -(x - 3) ** 2 + 10 
 
def particle_swarm(): 
    n = 10     w = 0.5     c1 = 1.5     c2 = 1.5 
    iterations = 50 
 
    position = [random.uniform(-10, 10) for i in range(n)] 
    velocity = [random.uniform(-1, 1) for i in range(n)] 
 
    pbest = position.copy() 
    gbest = max(pbest, key=fitness) 
 
    for it in range(iterations):         for i in range(n):             if fitness(position[i]) > fitness(pbest[i]):                 pbest[i] = position[i] 
 
            if fitness(pbest[i]) > fitness(gbest):                 gbest = pbest[i] 
 
            r1 = random.random()             r2 = random.random() 
 
            velocity[i] = (                 w * velocity[i] 
                + c1 * r1 * (pbest[i] - position[i]) 
                + c2 * r2 * (gbest - position[i]) 
            ) 
 
            position[i] += velocity[i] 
            position[i] = max(-10, min(10, position[i])) 
 
    print("Best Position:", round(gbest, 4)) 
    print("Maximum Fitness:", round(fitness(gbest), 4)) 
 
particle_swarm() 
