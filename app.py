
import sqlite3

def criar_banco():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            usuario TEXT,
            senha TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("admin", "senha_teste_123")
    )

    conexao.commit()
    return conexao



def realizar_login(conexao, usuario, senha):
    cursor = conexao.cursor()

    # Consulta parametrizada: os dados não alteram a estrutura SQL.
    consulta = """
        SELECT * FROM usuarios
        WHERE usuario = ? AND senha = ?
    """

    cursor.execute(consulta, (usuario, senha))
    resultado = cursor.fetchone()

    print("\nConsulta parametrizada executada.")

    if resultado:
        print("\nLogin realizado com sucesso!")
    else:
        print("\nUsuário ou senha incorretos.")



if __name__ == "__main__":
    banco = criar_banco()

    print("=== LABORATÓRIO GUARDIAI ===")
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    realizar_login(banco, usuario, senha)

    banco.close()
