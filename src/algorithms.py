import random


def dynamic_programming_knapsack(weights, values, capacity):
    """
    0/1 Knapsack problemini Dinamik Programlama ile çözer.
    Optimum sonucu verir.
    """

    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        weight = weights[i]
        value = values[i]

        for w in range(capacity, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)

    return dp[capacity]


def greedy_knapsack(weights, values, capacity):
    """
    0/1 Knapsack problemini değer/ağırlık oranına göre Greedy çözer.
    Hızlıdır ama her zaman optimum sonuç vermez.
    """

    items = []

    for i in range(len(weights)):
        ratio = values[i] / weights[i]
        items.append((ratio, weights[i], values[i]))

    items.sort(reverse=True)

    total_value = 0
    total_weight = 0

    for ratio, weight, value in items:
        if total_weight + weight <= capacity:
            total_weight += weight
            total_value += value

    return total_value


def genetic_algorithm_knapsack(
    weights,
    values,
    capacity,
    population_size=80,
    generations=150,
    mutation_rate=0.02
):
    """
    0/1 Knapsack problemini Genetik Algoritma ile yaklaşık olarak çözer.
    Kapasiteyi aşan bireyler onarılarak geçerli hale getirilir.
    """

    n = len(weights)

    def repair(individual):
        total_weight = sum(weights[i] for i in range(n) if individual[i] == 1)

        while total_weight > capacity:
            selected_items = [i for i in range(n) if individual[i] == 1]

            if not selected_items:
                break

            remove_index = random.choice(selected_items)
            individual[remove_index] = 0
            total_weight -= weights[remove_index]

        return individual

    def create_individual():
        individual = [0] * n
        item_indexes = list(range(n))
        random.shuffle(item_indexes)

        total_weight = 0

        for i in item_indexes:
            if total_weight + weights[i] <= capacity and random.random() < 0.5:
                individual[i] = 1
                total_weight += weights[i]

        return individual

    def fitness(individual):
        total_weight = 0
        total_value = 0

        for i in range(n):
            if individual[i] == 1:
                total_weight += weights[i]
                total_value += values[i]

        if total_weight > capacity:
            return 0

        return total_value

    def crossover(parent1, parent2):
        point = random.randint(1, n - 1)
        child = parent1[:point] + parent2[point:]
        return repair(child)

    def mutate(individual):
        for i in range(n):
            if random.random() < mutation_rate:
                individual[i] = 1 - individual[i]

        return repair(individual)

    population = [create_individual() for _ in range(population_size)]

    for _ in range(generations):
        population.sort(key=fitness, reverse=True)

        elite_count = max(2, population_size // 10)
        new_population = population[:elite_count]

        while len(new_population) < population_size:
            parent1 = random.choice(population[:population_size // 2])
            parent2 = random.choice(population[:population_size // 2])

            child = crossover(parent1, parent2)
            child = mutate(child)

            new_population.append(child)

        population = new_population

    best_individual = max(population, key=fitness)

    return fitness(best_individual)
