import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Variáveis de entrada (range de 0 a 1)
forca_adversario = ctrl.Antecedent(np.arange(0, 1.01, 0.01), 'forca_adversario')
importancia_jogo = ctrl.Antecedent(np.arange(0, 1.01, 0.01), 'importancia_jogo')

# Variável de saída (range de 0 a 100)
estrategia_jogo = ctrl.Consequent(np.arange(0, 101, 1), 'estrategia_jogo')


# Definindo as funções de pertinência

# Função de força
forca_adversario['fraco'] = fuzz.trimf(forca_adversario.universe, [0, 0, 0.5])
forca_adversario['medio'] = fuzz.trimf(forca_adversario.universe, [0, 0.5, 1])
forca_adversario['forte'] = fuzz.trimf(forca_adversario.universe, [0.5, 1, 1])

# Função de importancia
importancia_jogo['baixa'] = fuzz.trimf(importancia_jogo.universe, [0, 0, 0.5])
importancia_jogo['media'] = fuzz.trimf(importancia_jogo.universe, [0, 0.5, 1])
importancia_jogo['alta'] = fuzz.trimf(importancia_jogo.universe, [0.5, 1, 1])

# Função de estrategia
estrategia_jogo['defensiva'] = fuzz.trimf(estrategia_jogo.universe, [0, 0, 50])
estrategia_jogo['equilibrada'] = fuzz.trimf(estrategia_jogo.universe, [25, 50, 75])
estrategia_jogo['ofensiva'] = fuzz.trimf(estrategia_jogo.universe, [50, 100, 100])


forca_adversario.view() # Mostra o gráfico de força do adversário
plt.show()
importancia_jogo.view() # Mostra o gráfico de importancia de jogo
plt.show()
estrategia_jogo.view() # Mostra o gráfico de estrategia de jogo
plt.show()


# Regras fuzzy
rule1 = ctrl.Rule(forca_adversario['fraco'] & importancia_jogo['baixa'], estrategia_jogo['ofensiva'])
rule2 = ctrl.Rule(forca_adversario['fraco'] & importancia_jogo['alta'], estrategia_jogo['equilibrada'])
rule3 = ctrl.Rule(forca_adversario['forte'] & importancia_jogo['baixa'], estrategia_jogo['equilibrada'])
rule4 = ctrl.Rule(forca_adversario['forte'] & importancia_jogo['alta'], estrategia_jogo['defensiva'])


# Controle fuzzy
sistema_controle = ctrl.ControlSystem([rule1, rule2, rule3, rule4])
simulador = ctrl.ControlSystemSimulation(sistema_controle)


# Entrada dos valores
simulador.input['forca_adversario'] = 1.0  # Exemplo de adversário (0.0 - Fraco       1.0 - Forte)
simulador.input['importancia_jogo'] = 1.0  # Exemplo de importância de jogo (0.0 - Baixa       1.0 - Alta)


# Computar o resultado
simulador.compute()


# Mostrar a estratégia de jogo sugerida
print(f"Estratégia de jogo: {simulador.output['estrategia_jogo']:.2f}")
print(f"0 - Defensiva       100 - Ofensiva")
estrategia_jogo.view(sim=simulador)
plt.show()
