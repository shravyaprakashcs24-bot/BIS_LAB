import random 
 
def fitness(x): 
    return x * (31 - x) 
 
def initialize_population(size):     return [random.randint(0, 31) for i in range(size)] 
 
def selection(population): 
    a = random.choice(population)     b = random.choice(population) 
    return a if fitness(a) > fitness(b) else b 
 
def crossover(p1, p2): 
    return random.choice([p1, p2]) 
 
def mutation(x):     return random.randint(0, 31) 
 
def genetic_algorithm():     population = initialize_population(10)     mutation_rate = 0.1 
    generations = 50 
 
    for gen in range(generations):         new_population = [] 
 
        for i in range(10): 
            p1 = selection(population)             p2 = selection(population) 
 
            child = crossover(p1, p2) 
 
            if random.random() < mutation_rate: 
                child = mutation(child) 
 
            new_population.append(child) 
 
        population = new_population 
 
    best = max(population, key=fitness) 
 
    print("Best Solution:", best) 
    print("Maximum Fitness:", fitness(best)) 
 
genetic_algorithm() 
