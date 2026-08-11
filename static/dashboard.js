// Variável global para guardar o gráfico
let meuGrafico = null;

document.addEventListener("DOMContentLoaded", function() {
    console.log("🚀 Iniciando Dashboard...");

    // Tenta carregar ícones iniciais
    if (typeof feather !== 'undefined') {
        feather.replace();
    }

    carregarDadosBlindado();
});

// --- 1. FUNÇÃO DE EXCLUIR ---
async function excluirDoador(id) {
    if (confirm("⚠️ Tem certeza que deseja excluir este doador?")) {
        try {
            const resposta = await fetch(`/api/doadores/${id}`, {
                method: 'DELETE'
            });

            if (resposta.ok) {
                alert("✅ Doador excluído!");
                carregarDadosBlindado(); // Recarrega a tela
            } else {
                alert("Erro ao excluir. Tente novamente.");
            }
        } catch (erro) {
            console.error(erro);
            alert("Erro de conexão.");
        }
    }
}

// --- 2. CARREGAR DADOS ---
async function carregarDadosBlindado() {
    try {
        const resposta = await fetch('/api/doadores');
        let doadores = [];
        
        if (resposta.ok) {
            doadores = await resposta.json();
        }

        console.log(`📦 Doadores carregados: ${doadores.length}`);

        atualizarTabela(doadores);
        atualizarCards(doadores);
        desenharGrafico(doadores);

    } catch (erro) {
        console.error("❌ Erro geral:", erro);
    }
}

// --- 3. DESENHAR A TABELA (Aqui estava faltando a coluna) ---
function atualizarTabela(lista) {
    const tabela = document.getElementById('lista-doadores');
    if (!tabela) return;
    
    tabela.innerHTML = ""; 
    
    if (lista.length === 0) {
        tabela.innerHTML = "<tr><td colspan='5' style='text-align:center; padding:20px;'>Nenhum doador cadastrado ainda.</td></tr>";
        return;
    }

    // Pega os 5 últimos
    const ultimos = lista.slice().reverse().slice(0, 5);

    ultimos.forEach(d => {
        // Tratamento de nulos
        const nome = d.nome || d.nome_completo || "Desconhecido";
        const sangue = d.sangue || d.tipo_sanguineo || "?";
        const telefone = d.telefone || "---";
        const cpf = d.cpf || "---";
        const id = d.id; 

        // CRIAÇÃO DA LINHA (Note que agora tem 5 TDs)
        tabela.innerHTML += `
            <tr style="border-bottom: 1px solid #eee;">
                <td style="padding: 12px;">${nome}</td>
                
                <td style="padding: 12px;"><span style="color:#d32f2f; font-weight:bold;">${sangue}</span></td>
                
                <td style="padding: 12px;">${telefone}</td>
                
                <td style="padding: 12px; color:#666;">${cpf}</td>
                
                <td style="padding: 12px; text-align: center;">
    <button onclick="excluirDoador(${id})" style="color: white; background-color: red; border: none; padding: 5px 10px; cursor: pointer; border-radius: 4px;">
        EXCLUIR
    </button>
</td>
                </td>
            </tr>
        `;
    });
    
    // IMPORTANTE: Recarregar os ícones da lixeira
    if (typeof feather !== 'undefined') feather.replace();
}

// --- 4. ATUALIZAR NÚMEROS ---
function atualizarCards(lista) {
    const elTotal = document.getElementById('totalDoadors');
    const elBolsas = document.getElementById('totalBolsas');
    
    if (elTotal) elTotal.innerText = lista.length;
    if (elBolsas) elBolsas.innerText = lista.length > 0 ? lista.length : 0;
}

// --- 5. DESENHAR GRÁFICO ---
function desenharGrafico(lista) {
    const canvas = document.getElementById('stockChart');
    if (!canvas) return;

    const contagem = { 'A+': 0, 'A-': 0, 'B+': 0, 'B-': 0, 'AB+': 0, 'AB-': 0, 'O+': 0, 'O-': 0 };
    
    lista.forEach(d => {
        let tipo = d.sangue || d.tipo_sanguineo;
        if (tipo) {
            tipo = tipo.trim().toUpperCase();
            if (contagem[tipo] !== undefined) {
                contagem[tipo]++;
            }
        }
    });

    if (meuGrafico) meuGrafico.destroy();

    meuGrafico = new Chart(canvas, {
        type: 'bar',
        data: {
            labels: Object.keys(contagem),
            datasets: [{
                label: 'Bolsas',
                data: Object.values(contagem),
                backgroundColor: '#d32f2f',
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: { y: { beginAtZero: true, ticks: { stepSize: 1 } } },
            plugins: { legend: { display: false } }
        }
    });
}