"""
ARQUIVO DE LABORATÓRIO — VERSÃO CORRIGIDA E VALIDADA (APPSEC)

Mitigações aplicadas em relação ao lab/app.py:
1. Consulta parametrizada (Prepared Statement com '?') para eliminar SQL Injection (CWE-89).
2. Armazenamento de senhas com hash seguro (scrypt + salt aleatório) em vez de texto puro.
3. Comparação em tempo constante (hmac.compare_digest) e remoção de logs com dados sensíveis.
"""

import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    """Gera hash seguro usando scrypt (biblioteca padrão do Python)."""
    if salt is None:
        salt = os.urandom(16)
    derived_key = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return salt, derived_key


def verificar_senha(password: str, salt: bytes, expected_hash: bytes) -> bool:
    """Compara o hash da senha em tempo constante."""
    _, calculated_hash = gerar_hash_senha(password, salt=salt)
    return hmac.compare_digest(calculated_hash, expected_hash)


def criar_banco_laboratorio() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com senhas armazenadas como hash + salt."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_salt BLOB NOT NULL,
            password_hash BLOB NOT NULL,
            role TEXT NOT NULL
        )
        """
    )

    usuarios_lab = [
        ("admin", "senha_lab_123", "admin"),
        ("estudante", "dio_lab_2026", "user"),
    ]
    for username, raw_password, role in usuarios_lab:
        salt, pwd_hash = gerar_hash_senha(raw_password)
        cursor.execute(
            "INSERT INTO usuarios (username, password_salt, password_hash, role) VALUES (?, ?, ?, ?)",
            (username, salt, pwd_hash, role),
        )

    conn.commit()
    return conn


def autenticar_usuario(conn: sqlite3.Connection, username: str, password: str):
    """
    CORRIGIDO: usa consulta parametrizada ('?'), separando a estrutura SQL dos dados.
    Qualquer entrada maliciosa é tratada estritamente como texto comum.
    """
    if not username or not password:
        return None

    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, password_salt, password_hash, role FROM usuarios WHERE username = ?",
        (username,),
    )
    registro = cursor.fetchone()
    if registro is None:
        return None

    user_id, found_username, salt, expected_hash, role = registro
    if not verificar_senha(password, salt, expected_hash):
        return None

    return (user_id, found_username, role)


def main() -> None:
    conn = criar_banco_laboratorio()
    print("=== Login de Laboratório (Versão Corrigida) ===")
    username = input("Usuário: ").strip()
    password = input("Senha: ")

    usuario = autenticar_usuario(conn, username, password)
    if usuario:
        print(f"Acesso permitido! Bem-vindo(a), {usuario[1]} (perfil: {usuario[2]}).")
    else:
        print("Usuário ou senha inválidos.")


if __name__ == "__main__":
    main()
