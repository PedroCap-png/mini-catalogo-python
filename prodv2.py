catalogo = []
def buscar(a):
    for i in catalogo:
        if a == i[0]:
            return i
def cadastrar():
        while True:
            try:
                cod = int(input('Digite o código: '))
                if cod < 0:
                    print('Código inválido!')
                resultado = buscar(cod)
                if resultado is not None:
                    print("Produto já cadastrado")
                    continue
                break
            except ValueError:
                print('Digite apenas números!')
        while True:
            name = input('Digite o nome: ').strip()
            if name == '':
                print('Digite o nome do produto!')
                continue
            break
        while True:
            try:
                preco = float(input('Digite o preço: '))
                if preco < 0:
                    print('Preço inválido')
                    continue
                break
            except ValueError:
                print('Digite apenas números!')
        catalogo.append([cod, name, preco])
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
    try:
        codigo = int(input('Digite o código do produto: '))
        resultado = buscar(codigo)
        if resultado is not None:
            print(f'Código: {resultado[0]}| Nome: {resultado[1]}| Preço: {resultado[2]}')
            return
        print('Código não encontrado!')
    except ValueError:
        print('Digite apenas números!')
def remover():
    try:
        codigo = int(input('Digite o código do produto que deseja remover: '))
        resultado = buscar(codigo)
        if resultado is not None:
            catalogo.remove(resultado)
            print('Produto removido!')
            return
        print('Código não encontrado!')
    except ValueError:
        print('Digite apenas números!')
def editar():
    try:
        codigo = int(input('Digite o código do produto: '))
        resultado = buscar(codigo)
        if resultado is not None:
            print('O que você deseja editar?\n1 - Nome\n2 - Preço')
            opcao = int(input('Escolha: '))
            if opcao == 1:
                novo = input('Digite o novo nome: ').strip()
                if novo == '':
                    print('Nome inválido!')
                    return
                resultado[1] = novo
                print('Nome atualizado!')
                return
            elif opcao == 2:
                newprice = float(input('Digite o novo preço: '))
                if newprice < 0:
                    print('Preço inválido!')
                    return
                resultado[2] = newprice
                print('Preço atualizado!')
                return
            return print('Opção inválida !')
        print('Código não encontrado!')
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
