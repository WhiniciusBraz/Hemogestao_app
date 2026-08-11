function showToast(msg, timeout=3500){
  let t = document.createElement('div');
  t.className='toast'; t.innerText = msg;
  Object.assign(t.style,{position:'fixed',right:'16px',bottom:'16px',background:'#111',color:'#fff',padding:'10px 12px',borderRadius:'8px',zIndex:9999});
  document.body.appendChild(t);
  setTimeout(()=> t.remove(), timeout);
}
function confirmDialog(message){ return new Promise(resolve => {
  if (confirm(message)) resolve(true); else resolve(false);
});}
