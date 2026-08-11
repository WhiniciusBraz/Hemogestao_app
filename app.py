from flask import Flask, jsonify, request, render_template
import mysql.connector

app = Flask(__name__)

# --- CONFIGURAÇÃO DO BANCO DE DADOS ---
# Verifique se a senha e o nome do banco estão corretos para o seu computador
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'SUA_SENHA_AQUI?', 
    'database': 'hemogestao_db' 
}

# ==========================================
# 1. ROTAS DAS TELAS (FRONTEND)
# ==========================================

@app.route('/')
def home():
    # Tela de Login
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/cadastro')
def cadastro():
    return render_template('cadastro-doador.html')

@app.route('/tela-estoque')
def estoque():
    return render_template('estoque.html')

@app.route('/relatorios')
def relatorios():
    return render_template('relatorios.html')

@app.route('/perfil')
def perfil():
    return render_template('perfil.html')

# ==========================================
# 2. API - DOADORES (Cadastro e Listagem)
# ==========================================

@app.route('/api/doadores', methods=['GET'])
def listar_doadores():
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor(dictionary=True)
        
        # Busca os dados com os apelidos certos para o Frontend
        sql = """
            SELECT 
                id,
                nome_completo AS nome, 
                cpf,
                data_nascimento AS nascimento,
                tipo_sanguineo AS sangue,
                telefone,
                email
            FROM doadores
        """
        cursor.execute(sql)
        lista = cursor.fetchall()
        
        cursor.close()
        conexao.close()
        return jsonify(lista)
    except Exception as e:
        print(f"Erro ao listar doadores: {e}")
        return jsonify({"erro": str(e)}), 500

@app.route('/api/doadores', methods=['POST'])
def cadastrar_doador():
    novo_doador = request.json
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        
        
        # Insere incluindo email e senha
        sql = """
            INSERT INTO doadores 
            (nome_completo, cpf, data_nascimento, tipo_sanguineo, telefone, email, senha) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        valores = (
            novo_doador.get('nome'), 
            novo_doador.get('cpf'), 
            novo_doador.get('nascimento'), 
            novo_doador.get('sangue'), 
            novo_doador.get('telefone'),
            novo_doador.get('email'),
            novo_doador.get('senha')
        )
        
        cursor.execute(sql, valores)
        conexao.commit()
        id_gerado = cursor.lastrowid
        
        cursor.close()
        conexao.close()
        return jsonify({"mensagem": "Doador cadastrado!", "id": id_gerado}), 201
    except Exception as e:
        print(f"Erro ao cadastrar: {e}")
        return jsonify({"erro": str(e)}), 500

@app.route('/api/doadores/<int:id_doador>', methods=['DELETE'])
def excluir_doador(id_doador):
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        
        # 1. Primeiro apaga as doações desse doador (para não dar erro de vínculo)
        cursor.execute("DELETE FROM doacoes WHERE id_doador = %s", (id_doador,))
        
        # 2. Depois apaga o doador
        cursor.execute("DELETE FROM doadores WHERE id = %s", (id_doador,))
        
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({"mensagem": "Doador excluído com sucesso!"}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    
# ==========================================
# 3. API - USUÁRIOS/EQUIPE (Perfil)
# ==========================================

@app.route('/api/usuarios', methods=['GET'])
def listar_usuarios_sistema():
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT id, nome, email, cargo FROM usuarios")
        lista = cursor.fetchall()
        cursor.close()
        conexao.close()
        return jsonify(lista)
    except Exception as e:
        print(f"Erro ao listar equipe: {e}")
        return jsonify({"erro": str(e)}), 500

@app.route('/api/usuarios', methods=['POST'])
def criar_usuario_sistema():
    novo_user = request.json
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        
        sql = "INSERT INTO usuarios (nome, email, senha, cargo) VALUES (%s, %s, %s, %s)"
        valores = (
            novo_user.get('nome'), 
            novo_user.get('email'), 
            novo_user.get('senha'), 
            novo_user.get('cargo', 'Funcionário')
        )
        
        cursor.execute(sql, valores)
        conexao.commit()
        
        cursor.close()
        conexao.close()
        return jsonify({"mensagem": "Usuário criado com sucesso!"}), 201
    except Exception as e:
        print(f"Erro ao criar usuário: {e}")
        return jsonify({"erro": str(e)}), 500

# ==========================================
# 4. API - ESTOQUE E DOAÇÕES (Novo!)
# ==========================================

@app.route('/api/estoque', methods=['GET'])
def ver_estoque():
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor(dictionary=True)
        
        # 1. Resumo: Conta APENAS bolsas com status 'Disponível'
        cursor.execute("""
            SELECT d.tipo_sanguineo, COUNT(*) as qtd, SUM(doc.volume_ml) as volume
            FROM doacoes doc
            JOIN doadores d ON doc.id_doador = d.id
            WHERE doc.status = 'Disponível'
            GROUP BY d.tipo_sanguineo
        """)
        resumo = cursor.fetchall()
        
        # 2. Histórico: Mostra as últimas entradas
        cursor.execute("""
            SELECT doc.id, d.nome_completo, d.tipo_sanguineo, doc.data_doacao, doc.localizacao, doc.status
            FROM doacoes doc
            JOIN doadores d ON doc.id_doador = d.id
            ORDER BY doc.data_doacao DESC
        """)
        historico = cursor.fetchall()
        
        cursor.close()
        conexao.close()
        return jsonify({"resumo": resumo, "historico": historico})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/api/doacao', methods=['POST'])
def nova_coleta(): # ENTRADA
    dados = request.json
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        
        # Insere como 'Disponível'
        sql = "INSERT INTO doacoes (id_doador, volume_ml, localizacao, status) VALUES (%s, %s, %s, 'Disponível')"
        valores = (dados['id_doador'], dados.get('volume', 450), dados.get('localizacao', 'Geladeira Padrão'))
        
        cursor.execute(sql, valores)
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({"mensagem": "Entrada registrada!"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/api/saida', methods=['POST'])
def registrar_saida(): # SAÍDA (NOVO!)
    dados = request.json
    tipo_sangue = dados.get('tipo_sanguineo')
    
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        
        # Lógica FIFO (First In, First Out): Pega a bolsa MAIS ANTIGA desse tipo que esteja disponível
        # Primeiro descobrimos qual ID vamos baixar
        sql_busca = """
            SELECT doc.id FROM doacoes doc
            JOIN doadores d ON doc.id_doador = d.id
            WHERE d.tipo_sanguineo = %s AND doc.status = 'Disponível'
            ORDER BY doc.data_doacao ASC
            LIMIT 1
        """
        cursor.execute(sql_busca, (tipo_sangue,))
        resultado = cursor.fetchone()
        
        if not resultado:
            return jsonify({"erro": f"Não há bolsas de {tipo_sangue} disponíveis no estoque!"}), 400
            
        id_bolsa = resultado[0]
        
        # Agora damos baixa nessa bolsa específica
        cursor.execute("UPDATE doacoes SET status = 'Utilizada' WHERE id = %s", (id_bolsa,))
        conexao.commit()
        
        cursor.close()
        conexao.close()
        return jsonify({"mensagem": f"Saída de 1 bolsa de {tipo_sangue} registrada com sucesso!"}), 200
        
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
# ==========================================
# INICIALIZAÇÃO DO SERVIDOR
# ==========================================

if __name__ == '__main__':
    # Permite acesso externo e mostra erros na tela
    app.run(host='0.0.0.0', port=5000, debug=True)