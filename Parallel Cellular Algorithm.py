import random 
 
def fitness(x):     return -(x - 3) ** 2 + 10 
 
def parallel_cellular():     size = 5     iterations = 50 
 
    grid = [ 
        [random.uniform(-10, 10) for j in range(size)] 
        for i in range(size) 
    ] 
 
    for it in range(iterations):         new_grid = [[0 for j in range(size)] for i in range(size)] 
 
        for i in range(size):             for j in range(size): 
                neighbours = [grid[i][j]] 
                 if i > 0: 
                    neighbours.append(grid[i-1][j]) 
                 if i < size - 1: 
                    neighbours.append(grid[i+1][j]) 
                 if j > 0: 
                    neighbours.append(grid[i][j-1]) 
                 if j < size - 1: 
                    neighbours.append(grid[i][j+1]) 
 
                best = max(neighbours, key=fitness) 
 
                new_grid[i][j] = best + random.uniform(-0.2, 0.2) 
                new_grid[i][j] = max(-10, min(10, new_grid[i][j])) 
 
        grid = new_grid 
 
    best = max( 
        [x for row in grid for x in row],         key=fitness 
    ) 
 
    print("Best Cell Position:", round(best, 4)) 
    print("Maximum Fitness:", round(fitness(best), 4)) 
 
parallel_cellular() 
 
