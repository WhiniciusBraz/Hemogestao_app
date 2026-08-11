async function loadEstoque(){
  const rows = await apiGetEstoque();
  const tbody = document.querySelector('#estoqueTable tbody');
  tbody.innerHTML = '';
  rows.forEach(r=>{
    const tr = document.createElement('tr');
    tr.innerHTML = `<td>${r.id}</td><td>${r.tipo}</td><td>${r.componente}</td><td>${r.coleta}</td><td>${r.validade}</td><td>${r.local}</td><td>${r.status}</td>
      <td><button class="btn ghost" onclick="showDetalhe(${r.id})">Ver</button></td>`;
    tbody.appendChild(tr);
  });
}
function showDetalhe(id){ showToast('Abrir detalhe + ações (placeholder) id:'+id); }
document.getElementById('btnFilter') && document.getElementById('btnFilter').addEventListener('click', loadEstoque);
loadEstoque();
