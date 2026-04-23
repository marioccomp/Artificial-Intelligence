# Enclose.Horse - Buscas em IA 🐎

Este repositório contém a minha implementação do trabalho prático de Inteligência Artificial (UFRRJ). A ideia é ler mapas em formato `.txt` de uma variação do jogo "enclose.horse" e usar algoritmos de busca clássicos para achar a menor rota de fuga para o cavalo.

Se o cavalo estiver preso no mapa sem saída, o algoritmo varre o espaço disponível e calcula a pontuação coletando os itens presentes (Maçãs, Cerejas e Abelhas), além de contar as casas livres.

## Algoritmos Implementados
- **Busca em Largura (BFS)**: Acha o caminho ótimo (menor $d$).
- **Busca em Profundidade (DFS)**: Explorador kamikaze que vai até o fundo, mas erra feio no caminho mínimo.
- **A-Star (A*)**: O mais inteligente do grupo. Usa uma heurística de distância até as bordas para achar o caminho mínimo expandindo bem menos nós que a BFS.

## Como rodar o código

O projeto foi feito em Python puro, mas tem um bônus de visualização gráfica para você ver o cavalo fugindo em tempo real.

### Requisitos
Você vai precisar de duas libs para a animação do mapa rodar certinho:
```bash
pip install matplotlib numpy
```

### Executando no Terminal
Você pode rodar o arquivo principal em qualquer terminal:

```bash
python enclose_horse.py
```
O script é interativo! Ele vai te pedir duas coisas:
1. Qual mapa você quer carregar (eles ficam dentro da pasta `estados/`).
2. Qual dos 3 algoritmos você quer usar.

Após isso, ele vai imprimir no terminal as estatísticas da busca (Nós expandidos, Nós descobertos e Profundidade da Solução) e abrir uma janela plotando a animação do cavalo andando.

### Versão Notebook (Relatório)
Se quiser ler toda a explicação teórica, justificativas da modelagem e ver como os algoritmos se saem, basta abrir o Jupyter Notebook `enclose_horse_relatorio.ipynb`. Lá o código é executado e o passo a passo da disciplina está documentado.

**⚠️ Importante:** Se for rodar o notebook em serviços na nuvem (como o Google Colab), lembre-se de fazer o upload da pasta `estados/` junto com o notebook, pois ele precisa ler os mapas `.txt` de dentro dela!

---
Feito com ☕ por Mario Junior.
