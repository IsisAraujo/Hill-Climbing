## Relatório

### O que foi implementado
- Algoritmo 4 (Hill-Climbing) do Essentials of Metaheuristics: inicia com solução aleatória, gera um vizinho com Tweak, aceita o vizinho se melhorar a qualidade, e repete até esgotar o orçamento de avaliações da função objetivo. Adaptado para minimização (menor é melhor).
- Tweak escolhido: Algoritmo 8 (Bounded Uniform Convolution). Em cada dimensão, com probabilidade p, adiciona-se ruído uniforme em [-r, r] e aplica-se clamp aos limites [-100, 100]. Isso materializa “pequenas mudanças locais” e mantém factibilidade nos limites do problema.
- Funções objetivo: Sphere (convexa e suave) e Ackley (multimodal, com muitos mínimos locais). As fórmulas seguem as definições públicas de referência e documentação do pymoo.

### Parâmetros

• 10 variáveis de decisão (dimensões).

• Intervalo das variáveis: [-100, 100].

• 20 execuções independentes para cada problema.

• Máximo de 50.000 avaliações da função objetivo por execução.

• Salvar o valor final da função objetivo de cada uma das 20 execuções.

### Para executar o projeto

1. Instale as dependências:
       pip install -r requirements.txt
2. Rode os experimentos:
       python run_experiments.py

Os resultados serão salvos em `experiment_results.txt` e o gráfico em `execution_results.png`.



