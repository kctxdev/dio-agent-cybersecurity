"""
ARQUIVO DE LABORATÓRIO — USO EXCLUSIVAMENTE EDUCACIONAL (APPSEC)

Este código é INTENCIONALMENTE VULNERÁVEL a SQL Injection (CWE-89)
para ser analisado pelo DIO Agent especializado em cibersegurança.
Não utilize este padrão em ambientes reais ou de produção.
"""

import sqlite3


def criar_banco_laboratorio() -> sqlite3.Connection:
    """Cria um banco SQLite em memória apenas para o laboratório local."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password, role) VALUES ('admin', 'senha_lab_123', 'admin')"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password, role) VALUES ('estudante', 'dio_lab_2026', 'user')"
    )
    conn.commit()
    return conn


def autenticar_usuario(conn: sqlite3.Connection, username: str, password: str):
    """
    VULNERÁVEL: monta a consulta SQL concatenando diretamente os dados digitados.
    """
    cursor = conn.cursor()
    query = (
        "SELECT id, username, role FROM usuarios "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    print(f"[LAB DEBUG] Query executada: {query}")
    cursor.execute(query)
    return cursor.fetchone()


def main() -> None:
    conn = criar_banco_laboratorio()
    print("=== Login de Laboratório (Versão Vulnerável) ===")
    username = input("Usuário: ")
    password = input("Senha: ")

    usuario = autenticar_usuario(conn, username, password)
    if usuario:
        print(f"Acesso permitido! Bem-vindo(a), {usuario[1]} (perfil: {usuario[2]}).")
    else:
        print("Credenciais inválidas.")


if __name__ == "__main__":
    main()
