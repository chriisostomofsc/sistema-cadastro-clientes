# Sistema de Cadastro de Clientes
# Desenvolvido por Fernando Chrisostomo
# Projeto fictício para portfólio – Desenvolvedor Fullstack Jr / Analista de Dados em Formação

import sqlite3
from datetime import datetime

# Conexão com banco de dados SQLite
conn = sqlite3.connect('clientes.db')
cursor = conn.cursor()

# Criação da tabela de clientes
cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    telefone TEXT NOT NULL,
    data_cadastro TEXT NOT NULL
)
''')
conn.commit()

# Função para cadastrar cliente
def cadastrar_cliente():
    nome = input('Nome do cliente: ')
    email = input('Email do cliente: ')
    telefone = input('Telefone do cliente: ')
    data = datetime.now().strftime('%d/%m/%Y %H:%M')

    cursor.execute(
        'INSERT INTO clientes (nome, email, telefone, data_cadastro) VALUES (?, ?, ?, ?)',
        (nome, email, telefone, data)
    )
    conn.commit()
    print('Cliente cadastrado com sucesso!')

# Função para listar clientes
def listar_clientes():
    cursor.execute('SELECT * FROM clientes')
    clientes = cursor.fetchall()

    if not clientes:
        print('Nenhum cliente cadastrado.')
    else:
        for cliente in clientes:
            print(cliente)

# Função para atualizar cliente
def atualizar_cliente():
    id_cliente = input('Informe o ID do cliente: ')
    nome = input('Novo nome: ')
    email = input('Novo email: ')
    telefone = input('Novo telefone: ')

    cursor.execute(
        'UPDATE clientes SET nome = ?, email = ?, telefone = ? WHERE id = ?',
        (nome, email, telefone, id_cliente)
    )
    conn.commit()
    print('Cliente atualizado com sucesso!')

# Função para excluir cliente
def excluir_cliente():
    id_cliente = input('Informe o ID do cliente a ser excluído: ')

    cursor.execute('DELETE FROM clientes WHERE id = ?', (id_cliente,))
    conn.commit()
    print('Cliente excluído com sucesso!')

# Menu principal
def menu():
    while True:
        print('\n--- Sistema de Cadastro de Clientes ---')
        print('1 - Cadastrar cliente')
        print('2 - Listar clientes')
        print('3 - Atualizar cliente')
        print('4 - Excluir cliente')
        print('5 - Sair')

        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            cadastrar_cliente()
        elif opcao == '2':
            listar_clientes()
        elif opcao == '3':
            atualizar_cliente()
        elif opcao == '4':
            excluir_cliente()
        elif opcao == '5':
            print('Encerrando sistema...')
            break
        else:
            print('Opção inválida!')

menu()
conn.close()
