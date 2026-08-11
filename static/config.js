// --- ARQUIVO DE CONFIGURAÇÃO GLOBAL ---

// 1. Define a URL base do seu servidor Python
const BASE_URL = "http://127.0.0.1:5000";

// 2. Cria o objeto 'config' que o api.js está procurando
const config = {
    apiUrl: BASE_URL + "/api", // Resulta em: http://127.0.0.1:5000/api
    baseUrl: BASE_URL
};

// 3. Mantém compatibilidade caso algum script use o nome antigo
const API_BASE_URL = config.apiUrl;

console.log("✅ Configuração carregada com sucesso!", config);