async function login(email,password){
  const res = await apiLogin(email,password);
  localStorage.setItem('token', res.token);
  localStorage.setItem('user', JSON.stringify(res.user||{}));
  return res;
}
function logout(){
  localStorage.removeItem('token');
  localStorage.removeItem('user');
  window.location.href = 'index.html';
}
document.getElementById && document.getElementById('logoutBtn') && document.getElementById('logoutBtn').addEventListener('click', logout);

async function login(email, password) {

  // Login fictício apenas para testes
  if (email === "teste@hemogestao.com" && password === "123456") {
    localStorage.setItem("auth", JSON.stringify({ email }));
    return true;
  }

  throw new Error("Usuário ou senha inválidos");
}