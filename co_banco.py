import mysql.connector

# Essa é a MESMA configuração que seu site usa
config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'SUA_SENHA_AQUI', 
    'database': 'hemogestao_db' 
}

print("🔄 Conectando no banco usado pelo Python...")

try:
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    
    # 1. Cria a tabela DIRETAMENTE por aqui
    print("🛠️ Criando tabela 'usuarios'...")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(100) NOT NULL,
        email VARCHAR(100) NOT NULL UNIQUE,
        senha VARCHAR(100) NOT NULL,
        cargo VARCHAR(50) DEFAULT 'Funcionário'
    );
    """)
    
    # 2. Cria o Admin
    print("👤 Criando usuário Admin...")
    # Tenta inserir, se já existir (pelo email), ignora
    try:
        cursor.execute("""
        INSERT INTO usuarios (nome, email, senha, cargo)
        VALUES ('Admin Python', 'admin@python.com', '123456', 'Administrador')
        """)
    except mysql.connector.Error as err:
        print(f"   Aviso: {err.msg} (Talvez o usuário já exista)")

    conn.commit()
    
    # 3. Prova Real: Lista o que tem lá
    print("\n📋 TABELAS ENCONTRADAS AGORA:")
    cursor.execute("SHOW TABLES;")
    for tabela in cursor.fetchall():
        print(f" - {tabela[0]}")

    print("\n✅ SUCESSO! A tabela foi criada onde o Python consegue ver.")
    cursor.close()
    conn.close()

except mysql.connector.Error as err:
    print(f"❌ ERRO GRAVE: {err}")
    print("Verifique se a senha no arquivo app.py está correta.")