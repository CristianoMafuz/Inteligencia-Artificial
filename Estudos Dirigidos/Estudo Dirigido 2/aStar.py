import random

def calculaHeuristica(celula, destino):
    dist = abs(celula[0] - destino[0]) + abs(celula[1] - destino[1])
    return dist

def aStar(labirinto): #:maze
    inicio = (labirinto.rows, labirinto.cols)
    fronteira = []
    nosVisitados = []
    desempate = []
    option1 = False
    option2 = False
    option3 = True
    fronteira.append((inicio, 0, calculaHeuristica(inicio, labirinto._goal), 0))
    
    aStarPath = {}
    
    nosAnalisados = 0
    qualNo = 1

    while fronteira:
        fronteira.sort(key=lambda x: x[1] + x[2])
        desempate = [n for n in fronteira if n[1] + n[2] == fronteira[0][1] + fronteira[0][2]]

        if option1:
            #print("Opção 'aleatorio' selecionada")
            vertice, cost, _, _ = random.choice(desempate)
        elif option2:
            #print("Opção 'menor h' selecionada")
            desempate.sort(key=lambda x: x[2])
            #print(desempate)
            vertice, cost, _, _ = desempate[0]
        elif option3:
            #print("Opção 'mais recente' selecionada")
            desempate.sort(key=lambda x: x[3])
            vertice, cost, _, _ = desempate[-1]

        nosAnalisados += 1
        
        #print(fronteira)
        fronteira = [n for n in fronteira if n[0] != vertice]
        #print(fronteira)

        if vertice in nosVisitados:
            continue
        
        nosVisitados.append(vertice)

        if vertice == labirinto._goal:
            print("Objetivo encontrado")
            break

        movimentos = ["E", "S", "N", "W"]

        for d in movimentos:
            if labirinto.maze_map[vertice][d]:
                if d == 'E':
                    vizinho = (vertice[0], vertice[1] + 1)
                elif d == 'W':
                    vizinho = (vertice[0], vertice[1] - 1)
                elif d == 'N':
                    vizinho = (vertice[0] - 1, vertice[1])
                elif d == 'S':
                    vizinho = (vertice[0] + 1, vertice[1])
                
                if vizinho not in nosVisitados and vizinho not in fronteira:
                    h = calculaHeuristica(vizinho, labirinto._goal)
                    qualNo += 1
                    fronteira.append((vizinho, cost+1, h, qualNo))
                    aStarPath[vizinho] = vertice

    fwdPath = {}
    cell = labirinto._goal
    while cell != inicio:
        fwdPath[aStarPath[cell]] = cell
        cell = aStarPath[cell]
    
    #print(fwdPath)
    
    eficacia = len(fwdPath) / nosAnalisados if nosAnalisados > 0 else 0

    print("Total de nós no caminho:", len(fwdPath))
    print("Total de nós analisados:", nosAnalisados)
    print("Eficácia na resolução do labirinto:", eficacia)
    return fwdPath
