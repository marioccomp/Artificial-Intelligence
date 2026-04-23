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
                linha.append(0)
            # elif tabuleiro[i][j] in ["M", "A", "J"]:
            #     linha.append(2)  
            else:
                linha.append(1)  
        mapa.append(linha)

    mapa = np.array(mapa)

    plt.imshow(mapa, cmap="gray")

    for i in range(len(tabuleiro)):
        for j in range(len(tabuleiro[0])):
            if tabuleiro[i][j] == "M":
                plt.scatter(j, i, color="green", s=150, marker="o")  
            elif tabuleiro[i][j] == "A":
                plt.scatter(j, i, color="gold", s=150, marker="*")   
            elif tabuleiro[i][j] == "J":
                plt.scatter(j, i, color="purple", s=150, marker="v")

    if pos:
        plt.scatter(pos[1], pos[0], color="brown", s=200, marker="$🐎$") 

    plt.pause(.2)
    plt.clf()


def animar(tabuleiro, caminho):
    fig = plt.figure()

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
            return 1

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

def bfsFuga(tabuleiro, silencioso=False):
    pontuacao = 0
    inicio = acharCavalo(tabuleiro)

    if inicio is None:
        return None
    
    fila = deque()
    fila.append((inicio, [inicio]))  
    visitados = set()
    visitados.add(inicio)

    movimentos = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    ordem_visitas = []
    
    nos_expandidos = 0
    nos_descobertos = 1

    while fila:
        (linha, coluna), caminho = fila.popleft()
        nos_expandidos += 1
        pontuacao += calcularPontos(tabuleiro, linha, coluna)
        ordem_visitas.append((linha, coluna))

        if borda(tabuleiro, linha, coluna):
            if not silencioso:
                print(f"BFS escapou em {len(caminho)} passos. (Expandiu {nos_expandidos} nós e descobriu {nos_descobertos})")
            return caminho
        
        for lin, col in movimentos:
            novaLinha = linha + lin
            novaColuna = coluna + col
            novaPos = (novaLinha, novaColuna)
            if(posValida(tabuleiro, novaLinha, novaColuna)) and novaPos not in visitados:
                fila.append((novaPos, caminho + [novaPos]))
                visitados.add((novaLinha, novaColuna))
                nos_descobertos += 1
                
    if not silencioso:
        print(f"BFS: Cavalo ficou preso (Expandiu {nos_expandidos} nós e descobriu {nos_descobertos})")
        print("Pontuação total acumulada: ", pontuacao)
    return ordem_visitas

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
    ordem_visitas = []
    
    nos_expandidos = 0
    nos_descobertos = 1

    while pilha:
        (linha, coluna), caminho = pilha.pop()
        nos_expandidos += 1
        pontuacao += calcularPontos(tabuleiro, linha, coluna)
        ordem_visitas.append((linha, coluna))

        if borda(tabuleiro, linha, coluna):
            print(f"DFS escapou em {len(caminho)} passos. (Expandiu {nos_expandidos} nós e descobriu {nos_descobertos})")
            return caminho
        
        for lin, col in movimentos:
            novaLinha = linha + lin
            novaColuna = coluna + col
            novaPos = (novaLinha, novaColuna)
            if(posValida(tabuleiro, novaLinha, novaColuna)) and novaPos not in visitados:
                pilha.append((novaPos, caminho + [novaPos]))
                visitados.add((novaLinha, novaColuna))
                nos_descobertos += 1
                
    print(f"DFS: Cavalo ficou preso (Expandiu {nos_expandidos} nós e descobriu {nos_descobertos})")
    print("Pontuação total acumulada: ", pontuacao)
    return ordem_visitas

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
    ordem_visitas = []
    
    nos_expandidos = 0
    nos_descobertos = 1

    while fila:
        prioridade, (linha, coluna), caminho = heapq.heappop(fila)

        if (linha, coluna) in visitados:
            continue
            
        nos_expandidos += 1
        pontuacao += calcularPontos(tabuleiro, linha, coluna)
        ordem_visitas.append((linha, coluna))
        visitados.add((linha, coluna))

        if borda(tabuleiro, linha, coluna):
            print(f"A* escapou em {len(caminho)} passos. (Expandiu {nos_expandidos} nós e descobriu {nos_descobertos})")
            return caminho
        
        for lin, col in movimentos:
            novaLinha = linha + lin
            novaColuna = coluna + col
            novaPos = (novaLinha, novaColuna)
            if(posValida(tabuleiro, novaLinha, novaColuna)) and novaPos not in visitados:
                passosAtual = len(caminho)
                passosMin = heuristica(tabuleiro, novaLinha, novaColuna)
                heapq.heappush(fila, (passosAtual + passosMin, novaPos, caminho + [novaPos]))
                nos_descobertos += 1
                
    print(f"A*: Cavalo ficou preso (Expandiu {nos_expandidos} nós e descobriu {nos_descobertos})")
    print("Pontuação total acumulada: ", pontuacao)
    return ordem_visitas


while(True):
    print("Escolha o mapa:")
    print("1: entice.txt")
    print("2: geometry.txt")
    print("3: labirinto.txt")
    print("4: jardim.txt")
    print("5: preso.txt")

    mapa = int(input())

    if mapa == 1:
        tabuleiro = ler_estado("entice.txt")
    elif mapa == 2:
        tabuleiro = ler_estado("geometry.txt")
    elif mapa == 3:
        tabuleiro = ler_estado("labirinto.txt")
    elif mapa == 4:
        tabuleiro = ler_estado("jardim.txt")
    elif mapa == 5:
        tabuleiro = ler_estado("preso.txt")
    else:
        print("Mapa inválido")
        exit()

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
        if len(caminho) > 0 and borda(tabuleiro, caminho[-1][0], caminho[-1][1]):
            print("Tamanho do caminho:", len(caminho))
            caminho_min = bfsFuga(tabuleiro, silencioso=True)
            print("Tamanho do caminho mínimo:", len(caminho_min))

        animar(tabuleiro, caminho)

        
