

import heapq
from itertools import count


class HeapBinaria:

    def __init__(self, chave=None):
        self._dados = []
        self._chave = chave
        self._contador = count()

    def __len__(self):
        return len(self._dados)

    def vazia(self):
        return not self._dados

    def push(self, item):
        """Insere o item. O(log n)."""
        chave = self._chave(item) if self._chave else item
        self._dados.append((chave, next(self._contador), item))
        self._subir(len(self._dados) - 1)

    def pop(self):
        """Remove e devolve o item de maior prioridade. O(log n)."""
        if not self._dados:
            raise IndexError("pop de heap vazia")

        dados = self._dados
        dados[0], dados[-1] = dados[-1], dados[0]
        _, _, item = dados.pop()

        if dados:
            self._descer(0)

        return item

    def peek(self):
        """Devolve o próximo sem remover. O(1)."""
        if not self._dados:
            raise IndexError("peek de heap vazia")
        return self._dados[0][2]

    def _subir(self, i):
        dados = self._dados
        while i > 0:
            pai = (i - 1) // 2
            if dados[i] < dados[pai]:
                dados[i], dados[pai] = dados[pai], dados[i]
                i = pai
            else:
                break

    def _descer(self, i):
        dados = self._dados
        n = len(dados)
        while True:
            esq, dir_ = 2 * i + 1, 2 * i + 2
            menor = i
            if esq < n and dados[esq] < dados[menor]:
                menor = esq
            if dir_ < n and dados[dir_] < dados[menor]:
                menor = dir_
            if menor == i:
                break
            dados[i], dados[menor] = dados[menor], dados[i]
            i = menor


def ordenar_por_prioridade(itens, chave, metodo="heapq"):
    """Devolve a lista de itens em ordem de prioridade (menor chave primeiro)."""

    if metodo == "sort":
        return sorted(itens, key=chave)

    if metodo == "heapq":
        # (chave, n, item): n evita comparar os itens quando a chave empata
        heap = [(chave(item), n, item) for n, item in enumerate(itens)]
        heapq.heapify(heap)                                   # O(n)
        return [heapq.heappop(heap)[2] for _ in range(len(heap))]

    if metodo == "heap_propria":
        heap = HeapBinaria(chave)
        for item in itens:
            heap.push(item)
        return [heap.pop() for _ in range(len(heap))]

    raise ValueError(f"método desconhecido: {metodo}")
