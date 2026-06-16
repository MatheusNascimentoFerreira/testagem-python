import math
class Pessoa:
    def __init__(self, nome: str, idade: int, sexo: str):
        self.nome = nome
        self.idade = idade
        self.sexo = sexo
     
    def olá(self):
        print(f'{self.nome}: Olá, é um prazer conhecê-lo!')

class Engenheiro(Pessoa):
    def __init__(self, nome, idade, sexo, faculdade: str):
        super().__init__(nome, idade, sexo)
        self.faculdade = faculdade
        self.projetos = []
    
    def projetar(self, descricao: str):
        self.projetos.append(descricao)

class Militar(Pessoa):
    def __init__(self, nome, idade, sexo, cargo: str):
        super().__init__(nome, idade, sexo)
        self.cargo = cargo

    def apresentar(self):
        print(f'{self.nome}: {self.cargo} da força militar do Acre')

marcos = Pessoa('Marcos', 25, 'M')
julia = Engenheiro('Julia', 30, 'F', 'USP')
jefferson = Militar('Jefferson', 40, 'M', 'Coronel')

julia.projetar('Projeto de obra de igreja no centro de SP')
julia.projetar('Projeto de obra de bar no RJ')
julia.olá()

jefferson.apresentar()
jefferson.olá()

marcos.olá()

def quicksort(lista) -> list[int]: #O(N) assumindo que não existem valores iguais
    if len(lista) <= 1:
        return lista
    lst = lista[:]
    i, j = -1, 0
    pivot = lst[len(lst) - 1]
    for c in lst:
        if c < pivot or c == pivot:
            i += 1
            temp = lst[j]
            lst[j] = lst[i]
            lst[i] = temp
        j += 1
    metade1 = quicksort(lst[:lst.index(pivot)])
    metade2 = quicksort(lst[lst.index(pivot):])
    return metade1 + metade2

lista = [0, 4, 2, 5, 1, 9, 8, 7, 6, 3]
print(lista)
lista = quicksort(lista)
print(lista)

lista_dezenas = [100, 80, 90, 50, 10, 20, 60, 70, 30, 40]
print(lista_dezenas)
lista_dezenas = quicksort(lista_dezenas)
print(lista_dezenas)
'''
comandos git
git init
git add
git restore
git commit 
git diff
git log
git status
git branch
git checkout -b 
git merge (ramificação)
git remote add (origin) (url)
git push (origin) (ramificação)
git pull (origin) (ramificação)
git fetch
'''
