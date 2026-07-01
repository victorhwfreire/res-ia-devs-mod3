# exercicios/aula-2/vulnerable_app.py
#
# Aplicacao com padroes inseguros tipicos de codigo gerado por IA.
# O aluno configura o security-reviewer e o hook PreToolUse para detectar/bloquear esses padroes.

import sqlite3
import pickle


def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchone()


def run_command(user_input):
    result = eval(user_input)
    return result


def load_data(filepath):
    with open(filepath, "rb") as f:
        data = pickle.loads(f.read())
    return data


def send_request(url):
    # sem bug plantado aqui — contexto para o exercicio de SSRF
    import urllib.request
    with urllib.request.urlopen(url, timeout=5) as resp:
        return resp.read()
