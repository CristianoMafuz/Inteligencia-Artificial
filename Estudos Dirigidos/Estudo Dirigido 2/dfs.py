import random

def dfs(labirinto): #:maze
    inicio = (labirinto.rows, labirinto.cols)
    fronteira=[]
    nosVisitados=[]
    fronteira.append(inicio)
    
    dfsPath={}

    nosAnalisados = 0
    
    while fronteira !=[]:
        vertice=fronteira.pop()
        nosAnalisados += 1
        nosVisitados.append(vertice)
        
        if vertice == labirinto._goal:
            print("objetivo encontrado")
            break

        movimentos=["E", "S", "N", "W"]
        random.shuffle(movimentos)

        for d in movimentos:
            if labirinto.maze_map[vertice][d]==True:
                if d=='E':
                    vizinho=(vertice[0],vertice[1]+1)
                elif d=='W':
                    vizinho=(vertice[0],vertice[1]-1)
                elif d=='N':
                    vizinho=(vertice[0]-1,vertice[1])
                elif d=='S':
                    vizinho=(vertice[0]+1,vertice[1])
                
                if vizinho not in nosVisitados and vizinho not in fronteira:
                    fronteira.append(vizinho)
                    dfsPath[vizinho]=vertice
                

    fwdPath={}
    cell=labirinto._goal
    while cell != inicio:
        fwdPath[dfsPath[cell]]=cell
        cell=dfsPath[cell]
        
    
    eficacia = len(fwdPath) / nosAnalisados if nosAnalisados > 0 else 0

    print("Total de nós no caminho:", len(fwdPath))
    print("Total de nós analisados:", nosAnalisados)
    print("Eficácia na resolução do labirinto:", eficacia)
    return fwdPath