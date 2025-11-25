from flask import Flask, jsonify, request 
import mysql.connector

app = Flask(__name__)


db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Whinicius3007?', 
    'database': 'hemogestao_db'
}


@app.route('/')
def home():
    return jsonify({"mensagem": "API Hemogestão Online 🚀"})


@app.route('/doadores', methods=['GET'])
def listar_doadores():
    conexao = mysql.connector.connect(**db_config)
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM doadores")
    lista = cursor.fetchall()
    cursor.close()
    conexao.close()
    return jsonify(lista)


@app.route('/doadores', methods=['POST'])
def cadastrar_doador():
    novo_doador = request.json
    
    conexao = mysql.connector.connect(**db_config)
    cursor = conexao.cursor()
    

    sql = "INSERT INTO doadores (nome_completo, cpf, data_nascimento, tipo_sanguineo, telefone) VALUES (%s, %s, %s, %s, %s)"
    valores = (novo_doador['nome'], novo_doador['cpf'], novo_doador['nascimento'], novo_doador['sangue'], novo_doador['telefone'])
    
    try:
        cursor.execute(sql, valores)
        conexao.commit() 
        
        id_gerado = cursor.lastrowid 
        
        cursor.close()
        conexao.close()
        return jsonify({"mensagem": "Doador cadastrado!", "id": id_gerado}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500


@app.route('/estoque', methods=['GET'])
def ver_estoque():
    conexao = mysql.connector.connect(**db_config)
    cursor = conexao.cursor(dictionary=True)
    
 
    cursor.execute("SELECT * FROM vw_estoque_detalhado")
    estoque = cursor.fetchall()
    
    cursor.close()
    conexao.close()
    return jsonify(estoque)


@app.route('/doacao', methods=['POST'])
def nova_doacao():
    dados = request.json
    
    conexao = mysql.connector.connect(**db_config)
    cursor = conexao.cursor()
    
    try:
       
        cursor.callproc('sp_registrar_doacao', [
            dados['id_doador'], 
            dados['volume'], 
            dados['localizacao']
        ])
        conexao.commit() 
        
        cursor.close()
        conexao.close()
        return jsonify({"mensagem": "Doação registrada com sucesso!"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)