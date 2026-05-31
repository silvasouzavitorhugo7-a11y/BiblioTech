from conexao import conexao, cursor

def adicionar_livro():

    titulo_livro = input("Digite o titulo do livro: ")
    autor_livro = input("Digite o autor do livro: ")
    ano_livro = input("Digite a data de lançamento do livro (ANO-MÊS-DIA): ")
    disponivel_livro = input("Digite se o livro esta disponivel: ")

    sql = "INSERT INTO tbl_livros (titulo_livro, autor_livro, ano_livro, disponivel_livro) VALUES (%s, %s, %s, %s)"

    valores = (titulo_livro, autor_livro, ano_livro, disponivel_livro)

    cursor.execute(sql, valores)

    conexao.commit()

    print("Livro adicionado com sucesso!")
    
    
def remover_livro():
    id_livro = input("Digite o ID do livro: ")

    cursor.execute("SELECT * FROM tbl_livros WHERE id_livro = %s", (id_livro,))
    livro = cursor.fetchone()

    if not livro:
        print("Livro não encontrado!")
        return

    cursor.execute("DELETE FROM tbl_emprestimos WHERE id_livro = %s", (id_livro,))

    cursor.execute("DELETE FROM tbl_livros WHERE id_livro = %s", (id_livro,))

    conexao.commit()
    print("Livro removido com sucesso!")
    
    
def listar_livros():

    sql = "SELECT * FROM tbl_livros ORDER BY titulo_livro ASC"

    cursor.execute(sql)

    resultado = cursor.fetchall()

    print("===== LISTA DE LIVROS =====")

    for livro in resultado:

        status = "Disponível" if livro[4] else "Emprestado"

        print(f"""
ID Livro: {livro[0]}
Titulo Livro: {livro[1]}
Autor Livro: {livro[2]}
Ano Livro: {livro[3]}
Disponivel Livro: {status}
-------------------------
""")
        
        
def atualizar_livros():
    
    id_livro = input("Digite o ID do livro: ")
    
    titulo_livro = input("Novo título: ")
    autor_livro = input("Novo autor: ")
    ano_livro = input("Nova data (ANO-MÊS-DIA): ")
    
    sql = "UPDATE tbl_livros SET titulo_livro = %s, autor_livro = %s, ano_livro = %s WHERE id_livro = %s"

    valores = (titulo_livro, autor_livro, ano_livro, id_livro)

    cursor.execute(sql, valores)

    conexao.commit()

    if cursor.rowcount == 0:
        print("Livro não encontrado!")
    else:
        print("Livro atualizado com sucesso!")
