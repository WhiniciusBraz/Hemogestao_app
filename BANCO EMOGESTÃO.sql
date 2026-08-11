USE hemogestao_db;

-- 1. Adiciona a coluna de status
ALTER TABLE doacoes ADD COLUMN status VARCHAR(20) DEFAULT 'Disponível';

-- 2. Garante que tudo o que já existe fique como 'Disponível'
UPDATE doacoes SET status = 'Disponível' WHERE status IS NULL;

-- 3. Confirma
SELECT * FROM doacoes;