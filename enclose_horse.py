from collections import deque
import heapq
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
import numpy as np
import time
import os

def ler_estado(nome_arquivo):
    caminho = os.path.join("estados", nome_arquivo)

    with open(caminho, "r", encoding="utf-8") as f:
        linhas = f.readlines()

    h, v = map(int, linhas[0].split())

    tabuleiro = []

    for i in range(1, v + 1):
        linha = linhas[i].rstrip("\n")

        if len(linha) < h:
            linha = linha.ljust(h)

        tabuleiro.append(list(linha[:h]))

    return tabuleiro

pontuacao = 0

def mostrar(tabuleiro, pos=None):
    mapa = []

    for i in range(len(tabuleiro)):
        linha = []
        for j in range(len(tabuleiro[0])):
            if tabuleiro[i][j] in ["%", "+"]:
                linha.append(0)  # parede
            else:
                linha.append(1)  # livre
        mapa.append(linha)

    mapa = np.array(mapa)

    plt.imshow(mapa, cmap="gray")

    if pos:
        plt.scatter(pos[1], pos[0], color="red", s=200)  # cavalo

    plt.pause(1)
    plt.clf()


def animar(tabuleiro, caminho):
    fig = plt.figure()

    while plt.fignum_exists(fig.number):
        for pos in caminho:
            if not plt.fignum_exists(fig.number):
                break
            mostrar(tabuleiro, pos)


def calcularPontos(tabuleiro, linha, coluna):
    match tabuleiro[linha][coluna]:
        case "M": 
            return 10
        case "A": 
            return -5
        case "J":
            return 3
        case _:
            return 0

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
    if tabuleiro[linha][coluna] in ["%", "+"]:
        return False
    return True

def bfsFuga(tabuleiro):
    pontuacao = 0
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
        pontuacao += calcularPontos(tabuleiro, linha, coluna);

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
    print("O cavalo não conseguiu fugir, mas sua pontuação foi: ", pontuacao)
    return None

def dfsFuga(tabuleiro):
    pontuacao = 0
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
        pontuacao += calcularPontos(tabuleiro, linha, coluna);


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

    print("O cavalo não conseguiu fugir, mas sua pontuação foi: ", pontuacao)
    return None

def heuristica(tabuleiro, linha, coluna):
    distL1 = linha;
    distL2 = len(tabuleiro) - 1 - linha;
    distC1 = coluna;
    distC2 = len(tabuleiro[0]) - 1 - coluna;

    return min(distL1, distL2, distC1, distC2);

def aFuga(tabuleiro, heuristica):
    pontuacao = 0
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

        pontuacao += calcularPontos(tabuleiro, linha, coluna);
        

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
    print("O cavalo não conseguiu fugir, mas sua pontuação foi: ", pontuacao)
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

caminho = []

print("Escolha o mapa:")
print("1: entice.txt")
print("2: geometry.txt")

mapa = int(input())

if mapa == 1:
    tabuleiro = ler_estado("entice.txt")
elif mapa == 2:
    tabuleiro = ler_estado("geometry.txt")
else:
    print("Mapa inválido")
    exit()

while(True):
    escolha = int(input("Escolha qual algoritmo usar:\n1: BFS\n2: DFS\n3: A*\n"))
    match escolha:
        case 1:
            caminho = bfsFuga(tabuleiro)
        case 2:
            caminho = dfsFuga(tabuleiro)
        case 3:
            caminho = aFuga(tabuleiro, heuristica)
        case _:
            print("Faça uma escolha valida")

    if(caminho is not None): 
        animar(tabuleiro, caminho)

        
