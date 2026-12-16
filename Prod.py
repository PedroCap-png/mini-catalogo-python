catalogo = []

def cadastrar():
    try:
        cod = int(input('Digite o código: '))
        for rep in range(len(catalogo)):
            if cod == catalogo[rep][0]:
                return print("Produto já cadastrado")
        name = input('Digite o nome: ')
        preco = float(input('Digite o preço: '))
        catalogo.append([cod, name, preco])
        print('Produto adicionado! ')
    except ValueError:
        print('Digite apenas números!')
def exibir():
    for item in catalogo:
        print(f'Código:{item[0]} | Nome: {item[1]}| Preço: {item[2]}')
def ordenar():
    n = len(catalogo)
    for i in range(n):
        for j in range(n - i - 1):
            if catalogo[j][0] > catalogo[j + 1][0]:
                catalogo[j], catalogo[j + 1] = catalogo[j + 1], catalogo[j]
    print('Catálogo ordenado')
def buscar():
    try:
        codigo = int(input('Digite o código do produto: '))
        for c in catalogo:
            if c[0] == codigo:
                print(f'Código: {c[0]}| Nome: {c[1]}| Preço: {c[2]}')
                return
        print('Código não encontrado!')
    except ValueError:
        print('Digite apenas números!')
def remover():
    try:
        codigo = int(input('Digite o código do produto que deseja remover: '))
        for c in catalogo:
            if c[0] == codigo:
                catalogo.remove(c)
                print('Produto removido!')
                return
        print('Código não encontrado!')
    except ValueError:
        print('Digite apenas números!')
def editar():
    try:
        codigo = int(input('Digite o código do produto: '))
        for i in range(len(catalogo)):
            if catalogo[i][0] == codigo:
                print('O que você deseja editar?\n1 - Nome\n2 - Preço')
                opcao = int(input('Escolha: '))
                if opcao == 1:
                    novo = input('Digite o novo nome: ')
                    catalogo[i][1] = novo
                    print('Nome atualizado!')
                    return
                elif opcao == 2:
                    newprice = float(input('Digite o novo preço: '))
                    catalogo[i][2] = newprice
                    print('Preço atualizado!')
                    return
                else:
                    print('Opção inválida!')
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
                buscar()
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