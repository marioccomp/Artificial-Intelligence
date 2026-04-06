from collections import deque
import heapq
import matplotlib.pyplot as plt
import numpy as np
import time

def mostrar(tabuleiro, pos=None):
    mapa = []

    for i in range(len(tabuleiro)):
        linha = []
        for j in range(len(tabuleiro[0])):
            if tabuleiro[i][j] == "#":
                linha.append(0)  # parede
            else:
                linha.append(1)  # livre
        mapa.append(linha)

    mapa = np.array(mapa)

    plt.imshow(mapa, cmap="gray")

    if pos:
        plt.scatter(pos[1], pos[0], color="red")  # cavalo

    plt.pause(1)
    plt.clf()


def animar(tabuleiro, caminho):
    plt.figure()

    for pos in caminho:
        mostrar(tabuleiro, pos)

    plt.show()

tabuleiro = [
    [".", ".", ".", ".", ".", "."],
    [".", ".", "#", "#", ".", "."],
    [".", ".", ".", "C", ".", "."],
    [".", ".", "#", ".", ".", "."],
    [".", ".", ".", ".", "#", "."]
  
]

def acharCavalo(tabuleiro):
    for i in range(len(tabuleiro)):
        for j in range(len(tabuleiro[0])):
            if tabuleiro[i][j] == "C":
                return (i, j)
    return None

def borda(tabuleiro, linha, coluna):
    linhas = len(tabuleiro)
    colunas = len(tabuleiro[0])

    return linha == 0 or linha == linhas - 1 or coluna == 0 or coluna == colunas - 1

def posValida(tabuleiro, linha, coluna):
    linhas = len(tabuleiro)
    colunas = len(tabuleiro[0])

    if linha < 0 or linha >= linhas:
        return False
    if coluna < 0 or coluna >= colunas:
        return False
    if tabuleiro[linha][coluna] == "#":
        return False
    return True

def bfsFuga(tabuleiro):
    inicio = acharCavalo(tabuleiro)

    if inicio is None:
        return None
    
    fila = deque()
    fila.append((inicio, [inicio]))  
    visitados = set()
    visitados.add(inicio)

    movimentos = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while fila:
        (linha, coluna), caminho = fila.popleft()

        if borda(tabuleiro, linha, coluna):
            print("Fugiiii ")
            print(caminho)
            return caminho
        
        for lin, col in movimentos:
            novaLinha = linha + lin
            novaColuna = coluna + col
            novaPos = (novaLinha, novaColuna)
            if(posValida(tabuleiro, novaLinha, novaColuna)) and novaPos not in visitados:
                fila.append((novaPos, caminho + [novaPos]));
                visitados.add((novaLinha, novaColuna))
    return None

def dfsFuga(tabuleiro):
    inicio = acharCavalo(tabuleiro)

    if inicio is None:
        return None
    
    pilha = []
    pilha.append((inicio, [inicio]))  
    visitados = set()
    visitados.add(inicio)

    movimentos = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while pilha:
        (linha, coluna), caminho = pilha.pop()

        if borda(tabuleiro, linha, coluna):
            print("Fugiiii ")
            print(caminho)
            return caminho
        
        for lin, col in movimentos:
            novaLinha = linha + lin
            novaColuna = coluna + col
            novaPos = (novaLinha, novaColuna)
            if(posValida(tabuleiro, novaLinha, novaColuna)) and novaPos not in visitados:
                pilha.append((novaPos, caminho + [novaPos]));
                visitados.add((novaLinha, novaColuna))
    return None

def heuristica(tabuleiro, linha, coluna):
    distL1 = linha;
    distL2 = len(tabuleiro) - 1 - linha;
    distC1 = coluna;
    distC2 = len(tabuleiro[0]) - 1 - coluna;

    return min(distL1, distL2, distC1, distC2);

def aFuga(tabuleiro, heuristica):
    inicio = acharCavalo(tabuleiro)

    if inicio is None:
        return None
    
    fila = []
    
    passosAtual = 0
    passosMin = heuristica(tabuleiro, inicio[0], inicio[1])
    heapq.heappush(fila, (passosAtual + passosMin, inicio, [inicio]))
    visitados = set()

    movimentos = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while fila:
        prioridade, (linha, coluna), caminho = heapq.heappop(fila)

        if (linha, coluna) in visitados:
            continue

        visitados.add((linha, coluna))

        if borda(tabuleiro, linha, coluna):
            print("Fugiiii ")
            print(caminho)
            return caminho
        
        for lin, col in movimentos:
            novaLinha = linha + lin
            novaColuna = coluna + col
            novaPos = (novaLinha, novaColuna)
            if(posValida(tabuleiro, novaLinha, novaColuna)) and novaPos not in visitados:
                passosAtual = len(caminho)
                passosMin = heuristica(tabuleiro, novaLinha, novaColuna)
                heapq.heappush(fila, (passosAtual + passosMin, novaPos, caminho + [novaPos]))
    return None




def printarMatriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            print(matriz[i][j], end=" ")
        print()


def printarCaminho(tabuleiro, caminho):
    for (linha, col) in caminho:
        tabuleiro[linha][col] = "C"
        printarMatriz(tabuleiro)
        print()

        tabuleiro[linha][col] = "."

caminho = bfsFuga(tabuleiro)
animar(tabuleiro, caminho)
# printarCaminho(tabuleiro, caminho)
caminho = dfsFuga(tabuleiro)
caminho = aFuga(tabuleiro, heuristica)

if caminho is None:
    print("F pro cavalo")

        
