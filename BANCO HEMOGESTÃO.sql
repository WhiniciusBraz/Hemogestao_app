USE hemogestao_db; -- Ou 'emogestao', use o nome que funcionou para você

-- Adiciona as colunas de email e senha na tabela existente
ALTER TABLE doadores
ADD COLUMN email VARCHAR(100),
ADD COLUMN senha VARCHAR(100);

-- Confirmação
SELECT * FROM doadores;