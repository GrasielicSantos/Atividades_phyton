# Lista inicial
lista = [4, 5, 3, 5]
print(f"Lista inicial: {lista}")

# Adiciona o número 2 ao final da lista
lista.append(2)
print(f"Após adicionar o número 2: {lista}")

# Insere o número -3 na posição 2
lista.insert(2, -3)
print(f"Após inserir -3 na posição 2: {lista}")

# Remove o número 4 (primeira ocorrência)
lista.remove(4)
print(f"Após remover o número 4: {lista}")

# Ordena a lista em ordem crescente
lista.sort()
print(f"Lista ordenada: {lista}")

# Ordena novamente (sem efeito, já está ordenada)
lista.sort()
print(f"Lista ordenada novamente (sem alteração): {lista}")

# Inverte a ordem dos elementos
lista.reverse()
print(f"Lista invertida: {lista}")

# Conta quantas vezes o número 5 aparece
qnt = lista.count(5)
print(f"Quantidade de vezes que o número 5 aparece: {qnt}")

# Remove o último elemento com pop()
exc = lista.pop()
print(f"Elemento removido com pop(): {exc}")
print(f"Lista após pop(): {lista}")

# Remove o elemento da posição 2
del lista[2]
print(f"Lista após remover o elemento na posição 2: {lista}")

# Remove os elementos da posição 2 até 4 (índice 2 até 4, não inclui o 5)
del lista[2:5]
print(f"Lista após remover elementos da posição 2 até 4: {lista}")

# Limpa todos os elementos da lista
lista.clear()
print(f"Lista final (limpa): {lista}")