def busca_sequencial(lista, procurado):
    for i in range(len(lista)):
        if lista[i] == procurado:
            return i #equivale a um break de Java
    return -1

nome = ["Mariana", "José", "João", "Benedito", "Geraldo", "Antônio"]

posicao = busca_sequencial(nome, "João")
print(posicao)
