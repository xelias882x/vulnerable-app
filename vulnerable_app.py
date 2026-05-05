import os
import sqlite3
import subprocess
import hashlib
from flask import Flask, request, render_template_string

app = Flask(__name__)

# --- SEVERIDADE: ALTA (CRITICAL/HIGH) ---

@app.route('/login')
def login():
    # 1. SQL Injection (Altíssima severidade)
    # O uso de f-strings para montar queries permite que um atacante manipule o banco de dados.
    username = request.args.get('username')
    query = f"SELECT * FROM users WHERE username = '{username}'"
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query) # Vulnerável
    return "Dados processados."

@app.route('/ping')
def ping():
    # 2. Command Injection (Execução remota de código)
    # Passar entrada do usuário diretamente para o shell do sistema.
    hostname = request.args.get('host')
    os.system(f"ping -c 1 {hostname}") # Vulnerável
    return "Ping enviado."


# --- SEVERIDADE: MÉDIA (MEDIUM) ---

@app.route('/profile')
def profile():
    # 3. Cross-Site Scripting (XSS) Refletido
    # Renderizar entrada do usuário sem sanitização no HTML.
    name = request.args.get('name', 'Convidado')
    template = f"<h1>Olá, {name}</h1>"
    return render_template_string(template) # Vulnerável

def hash_password(password):
    # 4. Uso de Algoritmo de Hash Fraco (MD5)
    # MD5 é vulnerável a colisões e ataques de dicionário rápidos.
    return hashlib.md5(password.encode()).hexdigest() # Vulnerável


# --- SEVERIDADE: BAIXA (LOW / INFO) ---

# 5. Hardcoded Credentials (Credenciais no código)
# Embora perigoso, scanners costumam classificar como 'Low' ou 'Medium' 
# dependendo do contexto (ex: variáveis de teste).
DB_PASSWORD = "admin_password_123" 

@app.route('/debug')
def debug():
    # 6. Informações de Depuração Expostas
    # Flask em modo debug ou retornar exceções completas ao usuário.
    try:
        1 / 0
    except Exception as e:
        return str(e), 500 # Revela detalhes internos do erro

if __name__ == '__main__':
    # 7. Insecure Hosting
    # Rodar o app ouvindo em todas as interfaces (0.0.0.0) e com debug ativo.
    app.run(host='0.0.0.0', port=5000, debug=True)