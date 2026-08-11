(async function(){
  const data = await apiGetRelatorios();
  const tipos = data.tipos;
  const labels = Object.keys(tipos);
  const values = Object.values(tipos);
  const ctx = document.getElementById('chartTipos').getContext('2d');
  new Chart(ctx, { type:'pie', data:{labels, datasets:[{data:values}]}});

  const coletas = data.coletasMes;
  const labels2 = Object.keys(coletas);
  const values2 = Object.values(coletas);
  const ctx2 = document.getElementById('chartColetas').getContext('2d');
  new Chart(ctx2, { type:'line', data:{labels:labels2, datasets:[{label:'Coletas',data:values2,fill:false}] } });
})();
