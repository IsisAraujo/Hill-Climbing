import os
import numpy as np
import matplotlib.pyplot as plt

def plot_execution_results(sphere_results, ackley_results, save_path='execution_results.png', show=True):
    """Gera o gráfico de evolução dos resultados por execução.
    Recebe os resultados (listas de floats) para Sphere e Ackley.
    """
    if sphere_results is None or ackley_results is None:
        raise ValueError("sphere_results e ackley_results devem ser fornecidos.")

    if len(sphere_results) != len(ackley_results):
        # Não é obrigatório que tenham o mesmo tamanho, mas ajustamos o eixo x separadamente
        max_len = max(len(sphere_results), len(ackley_results))
    else:
        max_len = len(sphere_results)

    # Configurar o gráfico
    plt.figure(figsize=(12, 8))

    runs_sphere = range(1, len(sphere_results) + 1)
    runs_ackley = range(1, len(ackley_results) + 1)

    # Plotar as linhas
    plt.plot(runs_sphere, sphere_results, 'b-o', linewidth=2.5, markersize=8,
             label='Sphere Function', alpha=0.8, markerfacecolor='lightblue', markeredgecolor='blue')
    plt.plot(runs_ackley, ackley_results, 'r-s', linewidth=2.5, markersize=8,
             label='Ackley Function', alpha=0.8, markerfacecolor='lightcoral', markeredgecolor='red')

    # Configurar labels e título
    plt.xlabel('Execução', fontsize=14, fontweight='bold')
    plt.ylabel('Melhor Fitness Encontrado', fontsize=14, fontweight='bold')
    plt.title('Evolução dos Resultados do Hill Climbing por Execução', fontsize=16, fontweight='bold')

    # Configurar legenda no canto inferior esquerdo
    plt.legend(fontsize=12, loc='lower left')

    # Configurar grid
    plt.grid(True, alpha=0.3, linestyle='--')

    # Configurar eixos
    plt.xticks(range(1, max_len + 1), fontsize=12)
    plt.yticks(fontsize=12)

    # Ajustar layout
    plt.tight_layout()

    # Salvar e mostrar
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    if show:
        plt.show()
    else:
        plt.close()

    # Mostrar estatísticas básicas (se listas não vazias)
    def stats(name, arr):
        if len(arr) == 0:
            print(f"\n{name}: sem dados.")
            return
        print(f"\n{name}:")
        print(f"  Melhor: {min(arr):.6f}")
        print(f"  Média:  {np.mean(arr):.6f}")
        print(f"  Pior:   {max(arr):.6f}")

    print("\n" + "="*50)
    print("ESTATÍSTICAS DOS RESULTADOS")
    print("="*50)
    stats("Sphere Function", sphere_results)
    stats("Ackley Function", ackley_results)


def _load_results_from_file(path="experiment_results.txt"):
    """Tenta carregar resultados salvos no formato usado por run_experiments.py"""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Arquivo '{path}' não encontrado.")
    with open(path, "r") as f:
        lines = [l.strip() for l in f if l.strip() != ""]
    sphere_vals = []
    ackley_vals = []
    section = None
    for line in lines:
        if line.lower().startswith("resultados") and "sphere" in line.lower():
            section = "sphere"
            continue
        if line.lower().startswith("resultados") and "ackley" in line.lower():
            section = "ackley"
            continue
        # tentar converter para float
        try:
            val = float(line)
        except ValueError:
            continue
        if section == "sphere":
            sphere_vals.append(val)
        elif section == "ackley":
            ackley_vals.append(val)
    return sphere_vals, ackley_vals


if __name__ == "__main__":
    # Ao executar sozinho, tenta carregar experiment_results.txt e plotar
    try:
        print("Carregando 'experiment_results.txt' e gerando gráfico...")
        s, a = _load_results_from_file("experiment_results.txt")
        plot_execution_results(s, a, save_path='execution_results.png', show=True)
        print("Gráfico salvo como 'execution_results.png'")
    except Exception as e:
        print(f"Erro ao gerar gráfico: {e}")
