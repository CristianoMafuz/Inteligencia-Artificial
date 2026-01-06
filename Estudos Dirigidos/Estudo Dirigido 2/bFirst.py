import random
import time

def calculaHeuristica(celula, destino):
    dist = abs(celula[0] - destino[0]) + abs(celula[1] - destino[1])
    return dist

def bFirst(labirinto): #:maze
    inicio = (labirinto.rows, labirinto.cols)
    fronteira = []
    nosVisitados = []
    fronteira.append((inicio, calculaHeuristica(inicio, labirinto._goal)))
    
    bFirstPath = {}

    nosAnalisados = 0
    
    while fronteira:
        fronteira.sort(key=lambda x: x[1])
        vertice, _ = fronteira.pop(0)
        nosAnalisados += 1
        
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
                    fronteira.append((vizinho, h))
                    bFirstPath[vizinho] = vertice

    fwdPath = {}
    cell = labirinto._goal
    while cell != inicio:
        fwdPath[bFirstPath[cell]] = cell
        cell = bFirstPath[cell]
    
    #print(fwdPath)
    
    eficacia = len(fwdPath) / nosAnalisados if nosAnalisados > 0 else 0

    print("Total de nós no caminho:", len(fwdPath))
    print("Total de nós analisados:", nosAnalisados)
    print("Eficácia na resolução do labirinto:", eficacia)
    
    return fwdPath
