import time
import random
import math
import heapq
import sys


def kk(array):
    length = len(array)
    negated = [-x for x in array]
    heapq.heapify(negated)
    for i in range(length-1):
        max = heapq.heappop(negated)
        second_max = heapq.heappop(negated)
        heapq.heappush(negated, (max-second_max))
    return -negated[0]


instances = 50
iterations = 25000


def generate_random_instance(array):
    length = len(array)
    random_sequence = []
    for i in range(length):
        choose = random.choice([1, -1])
        random_sequence.append(choose)
    return random_sequence


def calculate_residue(array, sequence):
    length = len(array)
    residue = 0
    for i in range(length):
        residue += array[i] * sequence[i]
    return abs(residue)


def repeated_random(array):
    best = generate_random_instance(array)
    for i in range(iterations):
        current = generate_random_instance(array)
        if calculate_residue(array, current) < calculate_residue(array, best):
            best = current
    return calculate_residue(array, best)


def find_neighbor(sequence):
    length = len(sequence)
    rand_i, rand_j = random.sample(range(length), 2)
    neighbor = sequence.copy()
    neighbor[rand_i] = rand_j
    return neighbor


def hill_climbing(array):
    best = generate_random_instance(array)
    for i in range(iterations):
        current_neighbor = find_neighbor(best)
        if calculate_residue(array, current_neighbor) < calculate_residue(array, best):
            best = current_neighbor
    return calculate_residue(array, best)


def threshold_calc(array, i, current, neighbor):
    nom = math.exp(-(calculate_residue(array, neighbor) -
                   calculate_residue(array, current)))
    denom = ((10**10) * (0.8 ** (i//300)))
    return nom/denom


def simulated_annealing(array):
    current = generate_random_instance(array)
    best = current.copy()
    for i in range(1, iterations+1):
        neighbor = find_neighbor(current)
        if calculate_residue(array, neighbor) < calculate_residue(array, current):
            current = neighbor
        else:
            # calculate probability of annealing
            threshold = threshold_calc(array, i, current, neighbor)
            if random.random() < threshold:
                current = neighbor
        if calculate_residue(array, current) < calculate_residue(array, best):
            best = current
    return calculate_residue(array, best)


def generate_random_partitioned_instance(array):
    length = len(array)
    random_sequence = []
    for i in range(length):
        choose = random.randint(0, length-1)
        random_sequence.append(choose)
    return random_sequence


def calculate_partitioned_residue(array, sequence):
    length = len(array)
    modified_array = [0] * length
    for i in range(length):
        modified_array[sequence[i]] += array[i]
    return (kk(modified_array))


def partitioned_repeated_random(array):
    best = generate_random_partitioned_instance(array)
    for i in range(iterations):
        current = generate_random_partitioned_instance(array)
        if calculate_partitioned_residue(array, current) < calculate_partitioned_residue(array, best):
            best = current
    return calculate_partitioned_residue(array, best)


def find_partitioned_neighbor(sequence):
    length = len(sequence)
    rand_i, rand_j = random.sample(range(length), 2)
    neighbor = sequence.copy()
    neighbor[rand_i] = -sequence[rand_i]
    neighbor[rand_j] = random.choice([sequence[rand_j], -sequence[rand_j]])
    return neighbor


def partitioned_hill_climbing(array):
    best = generate_random_partitioned_instance(array)
    for i in range(iterations):
        current_neighbor = find_partitioned_neighbor(best)
        if calculate_partitioned_residue(array, current_neighbor) < calculate_partitioned_residue(array, best):
            best = current_neighbor
    return calculate_partitioned_residue(array, best)


def partitioned_threshold_calc(array, i, current, neighbor):
    nom = math.exp(-(calculate_partitioned_residue(array, neighbor) -
                   calculate_partitioned_residue(array, current)))
    denom = ((10**10) * (0.8 ** (i//300)))
    return nom/denom


def partitioned_simulated_annealing(array):
    current = generate_random_partitioned_instance(array)
    best = current.copy()
    for i in range(1, iterations+1):
        neighbor = find_partitioned_neighbor(current)
        if calculate_partitioned_residue(array, neighbor) < calculate_partitioned_residue(array, current):
            current = neighbor
        else:
            # calculate probability of annealing
            threshold = partitioned_threshold_calc(array, i, current, neighbor)
            if random.random() < threshold:
                current = neighbor
        if calculate_partitioned_residue(array, current) < calculate_partitioned_residue(array, best):
            best = current
    return calculate_partitioned_residue(array, best)


def generate_test():
    size = 100
    array = []
    for i in range(size):
        array.append(random.randint(1, 10**12))
    return array


def main(flags):
    # Testing the algorithms
    # kk_results = open("kk_results.txt", "w")

    # kk_results.write("KK Algorithm Results\n residue, time \n")
    # for i in range(instances):
    #     array = generate_test()
    #     start = time.perf_counter()
    #     residue = kk(array)
    #     end = time.perf_counter()
    #     running = end - start
    #     kk_results.write(str(residue) + ", " + str(running) + "\n")

    # kk_results.close()

    # rr_results = open("rr_results.txt", "w")

    # rr_results.write("Repeated Random Algorithm Results\n residue, time \n")
    # for i in range(instances):
    #     array = generate_test()
    #     start = time.perf_counter()
    #     residue = repeated_random(array)
    #     end = time.perf_counter()
    #     running = end - start
    #     rr_results.write(str(residue) + ", " + str(running) + "\n")

    # rr_results.close()

    # hc_results = open("hc_results.txt", "w")

    # hc_results.write("Hill Climbing Algorithm Results\n residue, time \n")
    # for i in range(instances):
    #     array = generate_test()
    #     start = time.perf_counter()
    #     residue = hill_climbing(array)
    #     end = time.perf_counter()
    #     running = end - start
    #     hc_results.write(str(residue) + ", " + str(running) + "\n")

    # hc_results.close()

    # sa_results = open("sa_results.txt", "w")

    # sa_results.write(
    #     "Simulated Annealing Algorithm Results\n residue, time \n")
    # for i in range(instances):
    #     array = generate_test()
    #     start = time.perf_counter()
    #     residue = simulated_annealing(array)
    #     end = time.perf_counter()
    #     running = end - start
    #     sa_results.write(str(residue) + ", " + str(running) + "\n")

    # sa_results.close()

    # par_rr_results = open("par_rr_results.txt", "w")

    # par_rr_results.write(
    #     "Partitioned Repeated Random Algorithm Results\n residue, time \n")
    # for i in range(instances):
    #     array = generate_test()
    #     start = time.perf_counter()
    #     residue = partitioned_repeated_random(array)
    #     end = time.perf_counter()
    #     running = end - start
    #     par_rr_results.write(str(residue) + ", " + str(running) + "\n")

    # par_rr_results.close()

    # par_hc_results = open("par_hc_results.txt", "w")

    # par_hc_results.write(
    #     "Partitioned Hill Climbing Algorithm Results\n residue, time \n")
    # for i in range(instances):
    #     array = generate_test()
    #     start = time.perf_counter()
    #     residue = partitioned_hill_climbing(array)
    #     end = time.perf_counter()
    #     running = end - start
    #     par_hc_results.write(str(residue) + ", " + str(running) + "\n")

    # par_hc_results.close()

    # par_sa_results = open("par_sa_results.txt", "w")

    # par_sa_results.write(
    #     "Partitioned Simulated Annealing Algorithm Results\n residue, time \n")
    # for i in range(instances):
    #     array = generate_test()
    #     start = time.perf_counter()
    #     residue = partitioned_simulated_annealing(array)
    #     end = time.perf_counter()
    #     running = end - start
    #     par_sa_results.write(str(residue) + ", " + str(running) + "\n")

    # par_sa_results.close()

    # split arguments up into flags and values, Autograder
    array = []
    file = open(flags[2], "r")
    for arg in file:
        array.append(int(arg))
    file.close()

    algorithm = int(flags[1])
    if algorithm == 0:
        print(kk(array))
    elif algorithm == 1:
        print(repeated_random(array))
    elif algorithm == 2:
        print(hill_climbing(array))
    elif algorithm == 3:
        print(simulated_annealing(array))
    elif algorithm == 11:
        print(partitioned_repeated_random(array))
    elif algorithm == 12:
        print(partitioned_hill_climbing(array))
    elif algorithm == 13:
        print(partitioned_simulated_annealing(array))


# main()
# For the autograder
if __name__ == "__main__":
    main(sys.argv[1:])
