SELECT 
    doador, 
    data_validade, 
    f_dias_para_vencer(data_validade) AS dias_restantes,
    situacao 
FROM 
    vw_estoque_detalhado
WHERE 
    situacao = 'Em Estoque';