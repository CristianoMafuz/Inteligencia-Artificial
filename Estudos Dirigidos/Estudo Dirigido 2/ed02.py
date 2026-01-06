from pyamaze import maze, agent
from random import randint
from bfs import *
from dfs import *
from bFirst import *
from aStar import *

def execucaoMaze(tamanho:int=30, possibilidadeCaminhos:int=100, algoritmo:str="bfs"):
    
    goalX, goalY = randint(1,tamanho), 1
    
    m=maze(tamanho,tamanho)
    m.CreateMaze(goalX, goalY, loopPercent=possibilidadeCaminhos)
    
    # Inclusao do agente no ambiente
    a_bfs = agent(m, footprints=True, color='red')
    b_dfs = agent(m, footprints=True, color='blue')
    c_bFirst = agent(m, footprints=True, color='green')
    d_aStar = agent(m, footprints=True, color='dark')

    algoritmos = ['bfs', 'dfs', 'bFirst', 'aStar']
    resultados = {}
    
    for alg in algoritmos:
        print(f"Executando {alg}")
        start_time = time.time()
        
        if alg == 'bfs':
            path1 = bfs(m)
        elif alg == 'dfs':
            path1 = dfs(m)
        elif alg == 'bFirst':
            path1 = bFirst(m)
        elif alg == 'aStar':
            path1 = aStar(m)
        else:
            path1 = m.path
        
        end_time = time.time()
        exec_time = end_time - start_time
        
        resultados[alg] = {
            'path': path1,
            'tempo_execucao': exec_time,
        }
    
    for alg in algoritmos:
        print(f"Algoritmo: {alg}")
        print(f"Tempo de execução: {resultados[alg]['tempo_execucao']} segundos")
    
    m.tracePath({a_bfs: resultados['bfs']['path'], 
                 b_dfs: resultados['dfs']['path'],
                 c_bFirst: resultados['bFirst']['path'],
                 d_aStar: resultados['aStar']['path']})
    m.run()
    
    """
    if algoritmo=="bfs":
        print("Executando a busca em largura")
        path1=bfs(m)
        path2=bfs(m)
    elif algoritmo=="dfs":
        print("Executando a busca em profundidade")
        path1=dfs(m)
        path2=dfs(m)
    elif algoritmo=="bFirst":
        print("Executando a busca Best-First")
        path1=bFirst(m)
        path2=bFirst(m)
    elif algoritmo=="aStar":
        print("Executando a busca A*")
        path1=aStar(m)
        path2=aStar(m)
    else:
        path1 = m.path
  
    m.tracePath({a:path1, b:path2})
    m.run()
    """


if __name__=='__main__':
    execucaoMaze(tamanho=100, algoritmo="bFirst")