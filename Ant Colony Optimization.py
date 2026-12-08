import random 
 
def distance(a, b):     distances = [         [0, 10, 15, 20], 
        [10, 0, 35, 25], 
        [15, 35, 0, 30], 
        [20, 25, 30, 0] 
    ] 
    return distances[a][b] 
 
def ant_colony(): 
    n = 4     ants = 10     iterations = 50     alpha = 1     beta = 2 
    rho = 0.5 
 
    pheromone = [[1 for j in range(n)] for i in range(n)] 
 
    best_route = None 
    best_distance = float('inf') 
 
    for it in range(iterations):         for ant in range(ants):             route = [random.randint(0, n - 1)] 
 
            while len(route) < n:                 current = route[-1] 
                unvisited = [i for i in range(n) if i not in route] 
 
                probabilities = [] 
 
                for city in unvisited: 
                    p = (pheromone[current][city] ** alpha) * ( 
                        (1 / distance(current, city)) ** beta 
                    ) 
                    probabilities.append(p) 
 
                total = sum(probabilities) 
                probabilities = [p / total for p in probabilities] 
 
                next_city = random.choices( 
                    unvisited, weights=probabilities 
                )[0] 
 
                route.append(next_city) 
 
            total_distance = 0 
 
            for i in range(n - 1):                 total_distance += distance(route[i], route[i + 1]) 
 
            total_distance += distance(route[-1], route[0]) 
 
            if total_distance < best_distance:                 best_distance = total_distance 
                best_route = route.copy() 
 
            for i in range(n): 
                a = route[i]                 b = route[(i + 1) % n]                 pheromone[a][b] += 1 / total_distance                 pheromone[b][a] += 1 / total_distance 
 
        for i in range(n):             for j in range(n):                 pheromone[i][j] *= (1 - rho) 
 
    print("Best Route:", best_route + [best_route[0]]) 
    print("Shortest Distance:", best_distance) 
 
ant_colony() 
