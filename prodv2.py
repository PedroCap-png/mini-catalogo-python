catalogo = []
def buscar(a):
    for produto in catalogo:
        if a == produto[0]:
            return produto
def cadastrar():
        codigo = ler_codigo(cadastro=True)
        nome = ler_nome()
        preco = ler_preco()
        catalogo.append([codigo, nome, preco]) 
        print('Produto adicionado! ')
def exibir():
    if not catalogo:
        print('Catálogo vazio!')
        return
    for item in catalogo:
        print(f'Código:{item[0]} | Nome: {item[1]}| Preço: {item[2]}')
def ordenar():
    n = len(catalogo)
    for i in range(n):
        for j in range(n - i - 1):
            if catalogo[j][0] > catalogo[j + 1][0]:
                catalogo[j], catalogo[j + 1] = catalogo[j + 1], catalogo[j]
    print('Catálogo ordenado')
def buscar_produto():
    codigo = ler_codigo()
    resultado = buscar(codigo)
    if resultado is not None:
        print(f'Código: {resultado[0]}| Nome: {resultado[1]}| Preço: {resultado[2]}')
        return
    print('Código não encontrado!')
def remover():

    codigo = ler_codigo()
    resultado = buscar(codigo)
    if resultado is not None:
        catalogo.remove(resultado)
        print('Produto removido!')
        return
    print('Código não encontrado!')
def editar():  
    codigo = ler_codigo()
    resultado = buscar(codigo)
    if resultado is None:
        print('Código não encontrado!')
        return
    print('O que você deseja editar?\n1 - Nome\n2 - Preço')
    while True:
        try:
            opcao = int(input('Escolha: '))
        except ValueError:
            print('Digite apenas números!')
            continue
        if opcao != 1 and opcao != 2:
            print('Escolha a opção 1 ou a opção 2!')
            continue
        if opcao == 1:
            novo = ler_nome()
            resultado[1] = novo
            print('Nome atualizado!')
            return
        elif opcao == 2:
            newprice = ler_preco()
            resultado[2] = newprice
            print('Preço atualizado!')
            return
def ler_preco():
    while True:
        try:
            preco = float(input('Digite o preço: '))
            if preco < 0:
                print('Preço inválido!')
                continue
            return preco
        except ValueError:
            print('Digite apenas números!')
def ler_nome():
    while True:
        name = input('Nome: ').strip()
        if not name:
            print('Nome inválido')
            continue
        return name
def ler_codigo(cadastro=False):
    while True:
        try:
            codigo = int(input('Digite o código: '))
            if codigo < 0:
                print('Número inválido!')
                continue
            if cadastro:
                resultado = buscar(codigo)
                if resultado is not None:
                    print('Código já utilizado')
                    continue
            return codigo
        except ValueError:
            print('Digite apenas números!')
def menu():
    while True:
        print('1 - Cadastrar\n2 - Exibir\n3 - Ordenar\n4 - Buscar\n5 - Remover\n6 - Editar\n7 - Sair')
        try:
            opcao = int(input('Escolha uma opção: '))
            if opcao == 1:
                cadastrar()
            elif opcao == 2:
                exibir()
            elif opcao == 3:
                ordenar()
            elif opcao == 4:
                buscar_produto()
            elif opcao == 5:
                remover()
            elif opcao == 6:
                editar()
            elif opcao == 7:
                break
            else:
                print('Opção inválida!!!')
        except ValueError:
            print('Digite apenas um número inteiro!')
            continue
menu()
