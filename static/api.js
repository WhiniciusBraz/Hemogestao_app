// Verifica se o config foi carregado corretamente
if (typeof config === 'undefined') {
    console.error("❌ Erro Crítico: O arquivo config.js não foi carregado antes do api.js!");
}

// Define a URL base de forma segura (tenta usar config.apiUrl, se falhar usa string vazia)
const BASE_API = (typeof config !== 'undefined' && config.apiUrl) ? config.apiUrl : "/api";

console.log("📡 API conectada em:", BASE_API);

/**
 * Função genérica para fazer requisições (GET, POST, etc.)
 */
async function apiRequest(endpoint, method = 'GET', data = null) {
    // Garante que o endpoint comece com /
    const url = `${BASE_API}${endpoint.startsWith('/') ? endpoint : '/' + endpoint}`;
    
    const options = {
        method: method,
        headers: {
            'Content-Type': 'application/json'
        }
    };

    if (data) {
        options.body = JSON.stringify(data);
    }

    try {
        const response = await fetch(url, options);
        
        // Se a API retornar erro (404, 500, etc)
        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            throw new Error(errorData.erro || `Erro ${response.status}: Falha na requisição`);
        }

        return await response.json();
    } catch (error) {
        console.error(`❌ Erro na requisição (${method} ${endpoint}):`, error);
        throw error; // Repassa o erro para quem chamou a função tratar
    }
}

// Objeto 'api' que será usado pelos outros arquivos (dashboard.js, cadastro.js)
const api = {
    get: (endpoint) => apiRequest(endpoint, 'GET'),
    post: (endpoint, data) => apiRequest(endpoint, 'POST', data),
    put: (endpoint, data) => apiRequest(endpoint, 'PUT', data),
    delete: (endpoint) => apiRequest(endpoint, 'DELETE')
};