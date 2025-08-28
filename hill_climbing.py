import numpy as np

def bounded_uniform_convolution(solution, bounds, tweak_strength):
    """
    Algoritmo 8: Bounded Uniform Convolution (Tweak).
    Aplica uma perturbação uniforme a cada dimensão da solução, respeitando os limites.
    """
    new_solution = np.copy(solution)
    for i in range(len(new_solution)):
        # Adiciona uma perturbação aleatória entre -tweak_strength e tweak_strength
        new_solution[i] += np.random.uniform(-tweak_strength, tweak_strength)
        # Garante que a nova solução esteja dentro dos limites
        new_solution[i] = np.clip(new_solution[i], bounds[i][0], bounds[i][1])
    return new_solution

def hill_climbing(objective_function, dimensions, bounds, max_evaluations, tweak_strength):
    """
    Algoritmo 4: Hill-Climbing.
    Procura a melhor solução minimizando a função objetivo.
    """
    # Inicialização: Gera uma solução inicial aleatória dentro dos limites
    current_solution = np.array([np.random.uniform(bounds[i][0], bounds[i][1]) for i in range(dimensions)])
    current_evaluation = objective_function(current_solution)
    evaluations_count = 1

    best_solution = np.copy(current_solution)
    best_evaluation = current_evaluation

    while evaluations_count < max_evaluations:
        # Modificação: Gera uma nova solução aplicando o tweak
        new_solution = bounded_uniform_convolution(current_solution, bounds, tweak_strength)
        new_evaluation = objective_function(new_solution)
        evaluations_count += 1

        # Seleção: Se a nova solução for melhor (menor valor para minimização), adota-a
        if new_evaluation < current_evaluation:
            current_solution = np.copy(new_solution)
            current_evaluation = new_evaluation

            if new_evaluation < best_evaluation:
                best_solution = np.copy(new_solution)
                best_evaluation = new_evaluation

        # Se atingiu o limite de avaliações, para
        if evaluations_count >= max_evaluations:
            break

    return best_evaluation


