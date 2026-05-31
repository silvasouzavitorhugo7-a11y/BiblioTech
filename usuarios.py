from conexao import conexao, cursor

def adicionar_usuario():

    nome_usuario = input("Digite o nome do usuário: ")
    telefone_usuario = input("Digite o telefone do usuário: ")
    email_usuario = input("Digite o email do usuário: ")

    sql = "INSERT INTO tbl_usuarios (nome_usuario, telefone_usuario, email_usuario) VALUES (%s, %s, %s)"

    valores = (nome_usuario, telefone_usuario, email_usuario)

    cursor.execute(sql, valores)

    conexao.commit()

    print("Usuário adicionado com sucesso!")


def remover_usuario():
    id_usuario = input("Digite o ID do usuário: ")

    cursor.execute("SELECT * FROM tbl_usuarios WHERE id_usuario = %s", (id_usuario,))
    usuario = cursor.fetchone()

    if not usuario:
        print("Usuário não encontrado!")
        return

    cursor.execute("DELETE FROM tbl_emprestimos WHERE id_usuario = %s", (id_usuario,))

    cursor.execute("DELETE FROM tbl_usuarios WHERE id_usuario = %s", (id_usuario,))
    
    conexao.commit()
    print("Usuário removido com sucesso!")
    
    
def listar_usuarios():

    sql = "SELECT * FROM tbl_usuarios ORDER BY nome_usuario ASC"

    cursor.execute(sql)

    resultado = cursor.fetchall()

    print("===== LISTA DE USUÁRIOS =====")

    for usuario in resultado:
        
        print(f"""
ID Usuario: {usuario[0]}
Nome Usuario: {usuario[1]}
Telefone Usuario: {usuario[2]}
Email Usuario: {usuario[3]}
-------------------------
""")
        

def atualizar_usuario():

    id_usuario = input("Digite o ID do usuário: ")

    nome_usuario = input("Novo nome: ")
    telefone_usuario = input("Novo telefone: ")
    email_usuario = input("Novo email: ")

    sql = "UPDATE tbl_usuarios SET nome_usuario = %s, telefone_usuario = %s, email_usuario = %s WHERE id_usuario = %s"

    valores = (nome_usuario, telefone_usuario, email_usuario, id_usuario)

    cursor.execute(sql, valores)

    conexao.commit()

    if cursor.rowcount == 0:
        print("Usuário não encontrado!")
    else:
        print("Usuário atualizado com sucesso!")

