import numpy as np
from optimization_functions import sphere_function, ackley_function
from hill_climbing import hill_climbing
from plot_results import plot_execution_results

# Parâmetros comuns
DIMENSIONS = 10
BOUNDS = [(-100, 100)] * DIMENSIONS
MAX_EVALUATIONS = 50000
NUM_RUNS = 20
TWEAK_STRENGTH = 5.0

def run_experiment(objective_function, function_name):
    print(f"\nExecutando experimentos para: {function_name}")
    results = []
    for i in range(NUM_RUNS):
        print(f"  Execução {i+1}/{NUM_RUNS}...")
        best_val = hill_climbing(objective_function, DIMENSIONS, BOUNDS, MAX_EVALUATIONS, TWEAK_STRENGTH)
        results.append(best_val)
    return results

if __name__ == "__main__":
    sphere_results = run_experiment(sphere_function, "Sphere Function")
    ackley_results = run_experiment(ackley_function, "Ackley Function")

    print("\n--- Resultados Finais ---")
    print(f"Sphere Function: {sphere_results}")
    print(f"Ackley Function: {ackley_results}")

    # Salvar resultados em um arquivo de texto
    with open("experiment_results.txt", "w") as f:
        f.write("Resultados da Função Sphere:\n")
        for val in sphere_results:
            f.write(f"{val}\n")
        f.write("\nResultados da Função Ackley:\n")
        for val in ackley_results:
            f.write(f"{val}\n")

    print("Resultados salvos em 'experiment_results.txt'")

    # Gerar o gráfico usando os resultados obtidos (salva como 'execution_results.png')
    plot_execution_results(sphere_results, ackley_results, save_path='execution_results.png', show=True)


