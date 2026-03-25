# graph-routing-algorithm

# Dijkstra Routing Simulator

Implementação do algoritmo de Dijkstra para cálculo de caminhos mínimos em grafos ponderados, simulando o roteamento entre nós em uma rede.

## Contexto Acadêmico

Projeto desenvolvido no contexto acadêmico do Instituto Federal de São Paulo (IFSP), como parte das disciplinas relacionadas a algoritmos (matemática aplicada).

## Descrição

O sistema modela uma rede como um grafo ponderado utilizando matriz de adjacência e calcula o menor caminho a partir de um nó de origem para todos os demais nós.

A solução permite a construção dinâmica do grafo via entrada do usuário e a análise de múltiplas origens sem necessidade de reinicialização do programa.

## Funcionalidades

- Criação dinâmica de roteadores (nós)
- Definição de conexões e custos entre os nós
- Representação do grafo por matriz
- Cálculo de menor caminho com algoritmo de Dijkstra
- Exibição da distância mínima e do caminho percorrido
- Execução contínua para diferentes nós de origem

## Tecnologias

- Python
- NumPy

## Execução

Clone o repositório e instale as dependecias:

git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio

pip install numpy


Execute o programa:

python dijkstra_routing.py

## Observações

- Entrada de dados via terminal (CLI)
- Projeto com finalidade educacional
- Implementação sem uso de estruturas otimizadas como heap (fila de prioridade)
