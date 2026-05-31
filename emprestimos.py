from conexao import conexao, cursor

def cadastrar_emprestimo():
     
    id_livro = input("Digite o id do livro: ")
    id_usuario = input("Digite o id do usuario: ")
    data_emprestimo = input("Digite a data que foi emprestado (ANO-MÊS-DIA): ")
    data_devolucao_emprestimo = input("Digite a data que será devolvido (ANO-MÊS-DIA): ")

    sql_verificar = "SELECT disponivel_livro FROM tbl_livros WHERE id_livro = %s"
    
    cursor.execute(sql_verificar, (id_livro,))

    resultado = cursor.fetchone()

    if resultado is None:
        print("Livro não encontrado!")
        return

    if resultado[0] == 0:
        print("Livro indisponível!")
        return
    


    sql = "INSERT INTO tbl_emprestimos (id_livro, id_usuario, data_emprestimo, data_devolucao_emprestimo) VALUES (%s, %s, %s, %s)"

    valores = (id_livro, id_usuario, data_emprestimo, data_devolucao_emprestimo)

    cursor.execute(sql, valores)

    conexao.commit()



    sql_atualizar = "UPDATE tbl_livros SET disponivel_livro = FALSE WHERE id_livro = %s"

    cursor.execute(sql_atualizar, (id_livro,))

    conexao.commit()

    print("Emprestimo cadastrado com sucesso!")
    
    
def finalizar_emprestimo():

    id_emprestimo = input("Digite o ID do empréstimo: ")

    sql_busca = "SELECT id_livro FROM tbl_emprestimos WHERE id_emprestimo = %s"

    cursor.execute(sql_busca, (id_emprestimo,))

    resultado = cursor.fetchone()

    if resultado is None:
        print("Empréstimo não encontrado!")
        return

    id_livro = resultado[0]

    sql_finalizar = "UPDATE tbl_emprestimos SET emprestimo_ativo = FALSE WHERE id_emprestimo = %s"
    
    cursor.execute(sql_finalizar, (id_emprestimo,))

    sql_atualizar = "UPDATE tbl_livros SET disponivel_livro = TRUE WHERE id_livro = %s"

    cursor.execute(sql_atualizar, (id_livro,))

    conexao.commit()

    print("Empréstimo finalizado com sucesso!")
    
    
def listar_emprestimos():

    sql = "SELECT tbl_emprestimos.id_emprestimo, tbl_livros.titulo_livro, tbl_usuarios.nome_usuario, tbl_emprestimos.data_emprestimo, tbl_emprestimos.data_devolucao_emprestimo FROM tbl_emprestimos INNER JOIN tbl_livros ON tbl_emprestimos.id_livro = tbl_livros.id_livro INNER JOIN tbl_usuarios ON tbl_emprestimos.id_usuario = tbl_usuarios.id_usuario WHERE tbl_emprestimos.emprestimo_ativo = TRUE ORDER BY titulo_livro ASC"

    cursor.execute(sql)

    resultado = cursor.fetchall()

    print("===== LISTA DE EMPRÉSTIMOS =====")

    for emprestimo in resultado:

        print(f"""
ID Empréstimo: {emprestimo[0]}
Livro: {emprestimo[1]}
Usuário: {emprestimo[2]}
Data Empréstimo: {emprestimo[3]}
Data Devolução: {emprestimo[4]}
-------------------------
""")
        
        
def atualizar_emprestimos():

    id_emprestimo = input("Digite o ID do empréstimo: ")

    id_livro = input("Novo ID do livro: ")
    id_usuario = input("Novo ID do usuário: ")

    data_emprestimo = input("Nova data empréstimo (ANO-MÊS-DIA): ")

    data_devolucao_emprestimo = input("Nova data devolução (ANO-MÊS-DIA): ")

    sql = "UPDATE tbl_emprestimos SET id_livro = %s, id_usuario = %s, data_emprestimo = %s, data_devolucao_emprestimo = %s WHERE id_emprestimo = %s"

    valores = (id_livro, id_usuario, data_emprestimo, data_devolucao_emprestimo, id_emprestimo)

    cursor.execute(sql, valores)

    conexao.commit()

    if cursor.rowcount == 0:
        print("Empréstimo não encontrado!")
    else:
        print("Empréstimo atualizado com sucesso!")