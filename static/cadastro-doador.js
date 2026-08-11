document.getElementById('cadastroForm').addEventListener('submit', async (e)=>{
  e.preventDefault();
  const payload = {
    nome: document.getElementById('nome').value.trim(),
    cpf: document.getElementById('cpf').value.trim(),
    nascimento: document.getElementById('nasc').value,
    sexo: document.getElementById('sexo').value,
    tipo_sangue: document.getElementById('tipo_sangue').value,
    telefone: document.getElementById('telefone').value,
    email: document.getElementById('email').value.trim(),
    obs: document.getElementById('obs').value.trim()
  };

  if (!payload.nome || !payload.cpf) return showToast('Preencha nome e CPF');
  try{
    const res = await apiCreateDoador(payload);
    showToast('Doador criado com sucesso (id: '+res.id+')');
    setTimeout(()=> window.location.href='dashboard.html',600);
  }catch(err){
    showToast('Erro ao salvar doador');
    console.error(err);
  }
});
