from conexao import cursor

def login():

    print("===== LOGIN =====")

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    sql = "SELECT * FROM tbl_login WHERE usuario_login = %s AND senha_login = %s"

    valores = (usuario, senha)

    cursor.execute(sql, valores)

    resultado = cursor.fetchone()

    if resultado:
        print("Login realizado com sucesso!")
        return True

    else:
        print("Usuário ou senha incorretos!")
        return False