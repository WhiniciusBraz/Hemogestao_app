import mysql.connector

# Configuração SEM o nome do banco, apenas para entrar no servidor
config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'SUA_SENHA_AQUI'
}

print("Investigando o servidor MySQL...")

try:
    conexao = mysql.connector.connect(**config)
    cursor = conexao.cursor()
    
    # Pergunta ao servidor: "O que você tem aí?"
    cursor.execute("SHOW DATABASES;")
    
    bancos = cursor.fetchall()
    
    print("\nLISTA DE BANCOS ENCONTRADOS PELO PYTHON:")
    print("-" * 40)
    encontrou = False
    for banco in bancos:
        nome_banco = banco[0]
        print(f" -> {nome_banco}")
        if nome_banco == 'hemogestao_db':
            encontrou = True
            
    print("-" * 40)
    
    if encontrou:
        print("O banco 'hemogestao_db' ESTÁ AQUI! O erro anterior foi estranho.")
    else:
        print("O banco 'hemogestao_db' NÃO apareceu na lista acima.")
        print("DICA: Verifique se o nome na lista é diferente (ex: 'emogestao' sem H ou 'hemogestao' sem _db).")

    cursor.close()
    conexao.close()

except mysql.connector.Error as erro:
    print(f"O Python nem conseguiu entrar no servidor: {erro}")