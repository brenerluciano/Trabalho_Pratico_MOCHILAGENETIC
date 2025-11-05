import random
import matplotlib.pyplot as plt

# ===============================
# Função: Ler instância do arquivo
# ===============================
def read_items_from_file(filename):
    items = []
    with open(filename, 'r', encoding='utf-8') as file:
        capacity = int(file.readline().strip())
        n_items = int(file.readline().strip())

        for line in file:
            parts = line.strip().split(',')
            if len(parts) == 3:
                name = parts[0].strip()
                weight = int(parts[1].strip())
                value = int(parts[2].strip())
                items.append((name, weight, value))
    return capacity, items


# ===============================
# Função: Avaliação (fitness)
# ===============================
def fitness_function(individual, items, capacity):
    total_weight = 0
    total_value = 0
    for gene, item in zip(individual, items):
        if gene == 1:
            total_weight += item[1]
            total_value += item[2]

    # Penalização se exceder capacidade
    if total_weight > capacity:
        penalty = (total_weight - capacity)
        total_value -= penalty
        if total_value < 0:
            total_value = 0

    return total_value


# ===============================
# Função: Inicializar população
# ===============================
def initialize_population(size, num_items):
    return [[random.randint(0, 1) for _ in range(num_items)] for _ in range(size)]


# ===============================
# Seleção por torneio
# ===============================
def tournament_selection(population, fitnesses, k=3):
    selected = random.sample(list(zip(population, fitnesses)), k)
    best = max(selected, key=lambda x: x[1])
    return best[0].copy()


# ===============================
# Seleção por roleta
# ===============================
def roulette_selection(population, fitnesses):
    total_fitness = sum(fitnesses)
    if total_fitness == 0:
        return random.choice(population).copy()

    pick = random.uniform(0, total_fitness)
    current = 0
    for individual, fitness in zip(population, fitnesses):
        current += fitness
        if current > pick:
            return individual.copy()
    return population[-1].copy()


# ===============================
# Função: Cruzamento (crossover)
# ===============================
def crossover(parent1, parent2, crossover_rate):
    if random.random() < crossover_rate:
        if len(parent1) < 2:
            return parent1.copy()
        point = random.randint(1, len(parent1) - 1)
        child = parent1[:point] + parent2[point:]
        return child
    else:
        return parent1.copy()


# ===============================
# Função: Mutação
# ===============================
def mutate(individual, mutation_rate):
    for i in range(len(individual)):
        if random.random() < mutation_rate:
            individual[i] = 1 - individual[i]
    return individual


# ===============================
# Função principal do AG
# ===============================
def genetic_algorithm_knapsack(items, capacity, population_size=100, generations=200,
                               crossover_rate=0.8, mutation_rate=0.05, selection_method='tournament',
                               elitism=True):
    population = initialize_population(population_size, len(items))
    best_fitness_per_generation = []
    avg_fitness_per_generation = []

    for generation in range(generations):
        fitnesses = [fitness_function(ind, items, capacity) for ind in population]

        best_fitness = max(fitnesses)
        avg_fitness = sum(fitnesses) / len(fitnesses)

        best_fitness_per_generation.append(best_fitness)
        avg_fitness_per_generation.append(avg_fitness)

        new_population = []

        # Elitismo
        if elitism:
            best_individual = population[fitnesses.index(best_fitness)]
            new_population.append(best_individual.copy())

        # Seleção
        while len(new_population) < population_size:
            if selection_method == 'tournament':
                parent1 = tournament_selection(population, fitnesses)
                parent2 = tournament_selection(population, fitnesses)
            else:
                parent1 = roulette_selection(population, fitnesses)
                parent2 = roulette_selection(population, fitnesses)

            # Cruzamento e mutação
            child = crossover(parent1, parent2, crossover_rate)
            child = mutate(child, mutation_rate)
            new_population.append(child)

        population = new_population

    # Resultado final
    final_fitnesses = [fitness_function(ind, items, capacity) for ind in population]
    best_individual = population[final_fitnesses.index(max(final_fitnesses))]
    best_value = max(final_fitnesses)
    total_weight = sum(item[1] for i, item in enumerate(items) if best_individual[i] == 1)

    print(f"\nMelhor solução encontrada: {best_individual}")
    print(f"Valor total: {best_value}")
    print(f"Peso total: {total_weight}/{capacity}\n")

    # Gráfico da evolução
    plt.plot(best_fitness_per_generation, label='Melhor Fitness')
    plt.plot(avg_fitness_per_generation, label='Fitness Médio')
    plt.title("Evolução do Fitness ao Longo das Gerações")
    plt.xlabel("Geração")
    plt.ylabel("Fitness")
    plt.legend()
    plt.show()


# ===============================
# Função main
# ===============================
def main():
    filename = "instancia1.txt"  # Certifique-se de que o arquivo está na mesma pasta

    capacity, items = read_items_from_file(filename)

    # Parâmetros (pode alterar para testar diferentes comportamentos)
    population_size = 100
    generations = 200
    crossover_rate = 0.8
    mutation_rate = 0.05
    selection_method = 'tournament'  # ou 'roulette'
    elitism = True

    # Executa o algoritmo
    genetic_algorithm_knapsack(
        items, capacity,
        population_size=population_size,
        generations=generations,
        crossover_rate=crossover_rate,
        mutation_rate=mutation_rate,
        selection_method=selection_method,
        elitism=elitism
    )


if __name__ == "__main__":
    main()
