/* Offline 3D projection + display of Python-computed experiment results. */
(() => {
  'use strict';
  const DATA = window.LAB_RESULTS;
  if (!DATA) { document.body.textContent = 'Thiếu results.js. Giữ các tệp demo trong cùng thư mục.'; return; }
  const DT = DATA.metadata.step_hours;
  const $ = id => document.getElementById(id);
  const names = {raw:'Rule-base raw',normalized:'Rule-base chuẩn hóa',ontology:'RDF / ontology'};
  const colors = {pv:'#d49a28',grid:'#2476c7',battery:'#008778',load:'#596e7c',stop:'#b64042',soc:'#7453a6'};
  let scenario = DATA.scenarios[0], mode = 'ontology', step = 48, rack = 0, running = false;
  let yaw = -0.62, pitch = 0.62, zoom = 1, drag = null, lastFrame = 0, tick = 0;
  const canvas = $('scene'), ctx = canvas.getContext('2d'), chart = $('chart'), cc = chart.getContext('2d');
  let W = 800, H = 330, CW = 800, CH = 165;
  const f = (v,d=2) => Number(v).toLocaleString('vi-VN',{minimumFractionDigits:d,maximumFractionDigits:d});
  const current = () => scenario.modes[mode];
  const short = v => f(v,1);
  DATA.scenarios.forEach(s=>{let o=document.createElement('option');o.value=s.id;o.textContent=s.title;$('scenario').appendChild(o)});
  $('scenario').onchange=e=>{scenario=DATA.scenarios.find(s=>s.id===e.target.value);updateAll()};
  document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{mode=b.dataset.mode;updateAll()});
  $('timeline').oninput=e=>{step=+e.target.value;updateStep()};
  $('play').onclick=()=>{running=!running;$('play').textContent=running?'Ⅱ Tạm dừng':'▶ Chạy'};
  $('reset').onclick=()=>{step=0;updateStep()};
  $('term-list').innerHTML=DATA.source_terms.terms.map(t=>`<div><b>${t.label}</b> · <a href="${t.iri}" target="_blank" rel="noreferrer">${t.iri}</a></div>`).join('');

  function updateAll(){
    document.querySelectorAll('[data-mode]').forEach(b=>b.classList.toggle('active',b.dataset.mode===mode));
    $('scenario-description').textContent=scenario.description;
    const m=current().metrics;
    const tiles=[['Tiền điện cả ngày',f(m.energy_bill_usd),'USD',false],['Phụ tải chưa được cấp',f(m.unserved_kwh,3),'kWh',m.unserved_kwh>0.1],['Yêu cầu vi phạm giới hạn',f(m.attempted_constraint_violations,0),'lượt rack × bước',m.attempted_constraint_violations>0],['Rack tạm dừng',`${m.abstained_racks} / 4`,'rack',false],['Vi phạm sau interlock vật lý',f(m.physical_constraint_violations,0),'lượt · đã kiểm từ trạng thái plant',m.physical_constraint_violations>0]];
    $('metrics').innerHTML=tiles.map(([l,v,u,w])=>`<div class="metric ${w?'warn':''}"><span>${l}</span><strong>${v}</strong><small>${u}</small></div>`).join('');
    $('comparison').innerHTML=Object.entries(scenario.modes).map(([k,v])=>{const x=v.metrics;return `<tr class="${k===mode?'current':''}"><td>${names[k]}</td><td>${f(x.energy_bill_usd)}</td><td>${f(x.unserved_kwh,3)}</td><td>${f(x.terminal_soc_error_max*100,2)}</td><td>${f(x.attempted_constraint_violations,0)}</td><td>${f(x.physical_constraint_violations,0)}</td><td>${x.abstained_racks} / 4</td><td>${f(x.adapter_median_ms,3)}</td></tr>`}).join('');
    $('fairness-badge').textContent='Chuẩn hóa = RDF về kết quả vận hành';
    $('interpretation').textContent= scenario.id==='nominal'?'Kết quả ba chế độ trùng nhau. Ontology không tạo thêm mức tối ưu khi dữ liệu và quy tắc đã giống nhau. RDF trả thêm đường truy vấn và truy vết; chi phí xử lý metadata cao hơn trong phép đo cục bộ này.': scenario.id==='units'?'Lỗi ở raw phát sinh vì đọc °F như °C và bỏ qua đơn vị. Baseline rule-base chuẩn hóa sửa được lỗi tương đương RDF. Chênh lệch này là tác dụng của chuẩn hóa, không phải ưu thế riêng của ontology.':scenario.id==='missing'?'q là điện lượng tích lũy, không đủ để suy ra năng lượng khả dụng kWh. Hai chế độ có kiểm bằng chứng tạm dừng rack 4. Tiền điện phải đọc cùng điện chưa cấp và SOC cuối ngày; không chọn phương án chỉ vì hóa đơn thấp.':'Nhiệt độ buồng không đại diện cho bề mặt rack. Baseline chuẩn hóa và RDF cùng từ chối thông tin sai đối tượng/quá hạn. Interlock plant vẫn chặn mọi lệnh không an toàn của raw; số vi phạm ở đây đếm yêu cầu trước interlock.';
    updateTrace();updateStep();
  }

  function updateTrace(){
    $('racks').innerHTML=current().trace.map((t,i)=>`<button class="${i===rack?'active ':''}${!t.eligible?'stop':''}" data-rack="${i}">Rack ${i+1}</button>`).join('');
    document.querySelectorAll('[data-rack]').forEach(b=>b.onclick=()=>{rack=+b.dataset.rack;updateTrace()});
    const t=current().trace[rack];
    let html=`<p class="decision ${!t.eligible?'reject':''}">${t.decision}</p>`;
    if(t.reasons.length)html+=`<ul class="reasons">${t.reasons.map(r=>`<li>${r}</li>`).join('')}</ul>`;
    const labels={energy:'Năng lượng',max_power:'Giới hạn công suất',temperature:'Nhiệt độ'};
    if(!t.evidence.length){
      html+='<p>Raw dùng cùng số vendor nhưng giả định cố định đơn vị và bỏ qua quantity kind, đối tượng, vị trí, thời hạn và nguồn.</p>';
      scenario.vendor[rack].observations.forEach(o=>{html+=`<div class="assertion"><span class="label">${labels[o.field]}</span><div>${short(o.value)} ${o.unit}<small>Raw đọc số này như ${o.field==='energy'?'kWh':o.field==='max_power'?'kW':'degC'}</small></div></div>`});
    } else t.evidence.forEach(o=>{
      const norm=o.normalized===null?'chưa quy đổi':`${short(o.normalized)} ${o.field==='energy'?'kWh':o.field==='max_power'?'kW':'°C'}`;
      html+=`<div class="assertion ${o.status==='rejected'?'bad':''}"><span class="label">${labels[o.field]}</span><div>${short(o.raw_value)} ${o.raw_unit} → ${norm}<small><a href="${o.kind_iri}" target="_blank" rel="noreferrer">${o.kind}</a> · ${o.status==='accepted'?'đủ kiểm tra':'bị từ chối'}</small><small>Nguồn: ${o.source||'thiếu'} · ${o.assertion}</small></div></div>`;
    });
    html+=`<p style="font-size:11px;color:#657985;margin:10px 0 0">${mode==='ontology'?'SPARQL nối assertion → quantity kind → conversion rule → source.':'Baseline mạnh có cùng kiểm tra; không cần RDF để chạy các quy tắc này.'}</p>`;
    $('trace').innerHTML=html;
  }

  function updateStep(){
    $('timeline').value=step;
    const h=Math.floor(step/4),m=(step%4)*15;
    $('time').textContent=`${String(h).padStart(2,'0')}:${String(m).padStart(2,'0')}`;
    $('step-label').textContent=`${step+1} / 96`;
    const s=current().steps[step];
    $('physical-racks').innerHTML=s.soc.map((v,i)=>{const stopped=!current().canonical[i].eligible||s.interlock_flags[i].length>0;return `<div class="${stopped?'stopped':''}"><b>R${i+1} · ${Math.round(v*100)}% SOC</b><span>${Math.round(s.temperature_c[i])} °C · ${stopped?'DỪNG':short(s.rack_kw[i])+' kW'}</span></div>`}).join('');
    $('chart-readout').textContent=`Tải ${short(s.load_kw)} kW · PV ${short(s.pv_kw)} kW · Pin ${short(s.battery_kw)} kW`;
    drawScene(performance.now());drawChart();
  }

  function resize(){
    const dpr=Math.min(window.devicePixelRatio||1,2);
    W=canvas.clientWidth;H=canvas.clientHeight;
    canvas.width=W*dpr;canvas.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
    CW=chart.clientWidth;CH=chart.clientHeight;
    chart.width=CW*dpr;chart.height=CH*dpr;cc.setTransform(dpr,0,0,dpr,0,0);
    updateStep();
  }

  function project(x,y,z){
    const c=Math.cos(yaw),s=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
    const xx=x*c-z*s, zz=x*s+z*c;
    const yy=y*cp-zz*sp, depth=y*sp+zz*cp;
    const scale=Math.min(W/23,H/13)*zoom;
    return {x:W/2+xx*scale,y:H*.64-yy*scale,depth};
  }
  function poly(points,fill,stroke='#bacbd5'){
    ctx.beginPath();points.forEach((p,i)=>{if(i)ctx.lineTo(p.x,p.y);else ctx.moveTo(p.x,p.y)});ctx.closePath();ctx.fillStyle=fill;ctx.fill();if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=.8;ctx.stroke()}
  }
  function box(x,y,z,w,h,d,color,faces){
    const p=[project(x-w/2,y,z-d/2),project(x+w/2,y,z-d/2),project(x+w/2,y,z+d/2),project(x-w/2,y,z+d/2),project(x-w/2,y+h,z-d/2),project(x+w/2,y+h,z-d/2),project(x+w/2,y+h,z+d/2),project(x-w/2,y+h,z+d/2)];
    const all=[[[0,1,5,4],color[0]],[[1,2,6,5],color[1]],[[2,3,7,6],color[1]],[[3,0,4,7],color[0]],[[4,5,6,7],color[2]]];
    all.forEach(([ix,col])=>faces.push({p:ix.map(i=>p[i]),fill:col,depth:ix.reduce((v,i)=>v+p[i].depth,0)/4}));
  }
  function line3(a,b,color,width=2){const p=project(...a),q=project(...b);ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke()}
  function label3(x,y,z,text,sub,color='#203e51'){
    const p=project(x,y,z);ctx.textAlign='center';ctx.font='600 12px Segoe UI, Arial';const w=ctx.measureText(text).width+16;ctx.fillStyle='rgba(255,255,255,.94)';ctx.fillRect(p.x-w/2,p.y-15,w,sub?38:23);ctx.fillStyle=color;ctx.fillText(text,p.x,p.y);if(sub){ctx.font='11px Segoe UI, Arial';ctx.fillStyle='#586f7e';ctx.fillText(sub,p.x,p.y+15)}
  }
  function flow(a,b,color,value,now){
    const p=project(...a),q=project(...b);line3(a,b,color,Math.max(1.5,Math.min(4,Math.abs(value)/6)));
    if(Math.abs(value)<.1)return;let ph=(now/2200)%1;if(value<0)ph=1-ph;
    for(let j=0;j<3;j++){const t=(ph+j/3)%1;ctx.beginPath();ctx.arc(p.x+(q.x-p.x)*t,p.y+(q.y-p.y)*t,3,0,Math.PI*2);ctx.fillStyle=color;ctx.fill()}
  }

  function drawScene(now){
    if(!current())return;
    ctx.clearRect(0,0,W,H);
    const s=current().steps[step],cfg=current().canonical,faces=[];
    poly([project(-9,0,-4.8),project(9,0,-4.8),project(9,0,5),project(-9,0,5)],'#edf3f6','#dce6ec');
    for(let x=-8;x<=8;x+=2)line3([x,.01,-4.5],[x,.01,4.7],'#dde7ec',.6);
    for(let z=-4;z<=4;z+=2)line3([-8.5,.01,z],[8.5,.01,z],'#dde7ec',.6);
    // Ground-level energy bus and four battery branches.
    flow([-7,.12,-.7],[0,.12,-.7],colors.pv,s.pv_kw,now);
    flow([0,.12,-3.5],[0,.12,-.7],colors.grid,s.grid_kw,now);
    flow([0,.12,-.7],[7,.12,-.7],colors.load,s.load_kw,now);
    line3([-4,.1,2],[4,.1,2],'#91a9b5',1.5);
    for(let i=0;i<4;i++){
      const x=-4.2+i*2.8,stop=!cfg[i].eligible||s.interlock_flags[i].length>0;
      flow([x,.13,2],[x,.13,-.7],stop?colors.stop:colors.battery,s.rack_kw[i],now);
      box(x,0,2.3,1.8,3.2,1.3,stop?['#c9bbba','#b2a4a4','#e2d5d3']:['#4f737d','#375a67','#8cb0b9'],faces);
      for(let j=0;j<5;j++)box(x,.35+j*.5,2.3,1.68,.35,1.36,stop?['#e2c6c3','#bb9f9c','#e8d4d1']:['#add8ce','#7caea6','#c4e8dd'],faces);
    }
    // Photovoltaic array and load building, represented with 3D solids.
    box(-7,0,-1.5,2.6,.6,3.0,['#597c93','#45697e','#4d839c'],faces);
    for(let z=-2.6;z<0;z+=.85)for(let x=-7.9;x<-6;x+=.85)box(x,.61,z,.75,.04,.72,['#2c6a94','#235b82','#326f9d'],faces);
    box(7,0,-1.3,2.4,2.8,2.3,['#d2dce2','#b7c7d0','#e7edf1'],faces);
    box(7,2.8,-1.3,2.65,.15,2.55,['#a0b4bf','#8ba3af','#bdcdd6'],faces);
    box(0,0,-3.5,.3,3.7,.3,['#869ba8','#6d8491','#a6b9c4'],faces);
    box(0,3.2,-3.5,2.0,.18,.25,['#728d9d','#647d8d','#9fb5c1'],faces);
    faces.sort((a,b)=>a.depth-b.depth).forEach(v=>poly(v.p,v.fill));
    label3(-7,1.35,-1.2,'MẶT TRỜI',`${short(s.pv_kw)} kW`,colors.pv);
    label3(0,4.5,-3.5,'LƯỚI ĐIỆN',`${short(s.grid_kw)} / 28 kW`,colors.grid);
    label3(7,3.8,-1.3,'PHỤ TẢI',`${short(s.load_kw)} kW`,colors.load);
    for(let i=0;i<4;i++){
      let x=-4.2+i*2.8,stop=!cfg[i].eligible||s.interlock_flags[i].length>0;
      label3(x,3.9,2.3,`R${i+1} · ${Math.round(s.soc[i]*100)}%`,null,stop?colors.stop:colors.battery);
    }
    ctx.font='11px Segoe UI, Arial';ctx.textAlign='left';ctx.fillStyle='#637d8d';ctx.fillText('SOC và công suất: trạng thái plant sau interlock',16,H-15);
  }

  function drawChart(){
    cc.clearRect(0,0,CW,CH);
    const ss=current().steps,L=43,R=CW-41,T=12,B=CH-29;
    const X=k=>L+k/95*(R-L),Y=v=>B-v/50*(B-T),S=v=>B-v*(B-T);
    cc.font='10px Segoe UI, Arial';cc.textAlign='right';cc.strokeStyle='#e6edf1';cc.fillStyle='#6c8090';
    [0,20,40].forEach(v=>{cc.beginPath();cc.moveTo(L,Y(v));cc.lineTo(R,Y(v));cc.stroke();cc.fillText(v,L-8,Y(v)+3)});
    cc.textAlign='left';cc.fillText('kW',9,13);cc.textAlign='right';[0,.5,1].forEach(v=>cc.fillText(Math.round(v*100)+'%',CW-3,S(v)+3));
    cc.textAlign='center';[0,6,12,18,23.75].forEach(h=>{cc.fillText(h===23.75?'24h':h+'h',X(h/DT),CH-10)});
    [[ss.map(s=>s.load_kw),colors.load,[]],[ss.map(s=>s.pv_kw),colors.pv,[]],[ss.map(s=>s.grid_kw),colors.grid,[]]].forEach(([arr,col,dash])=>{cc.beginPath();arr.forEach((v,i)=>i?cc.lineTo(X(i),Y(v)):cc.moveTo(X(i),Y(v)));cc.strokeStyle=col;cc.lineWidth=1.7;cc.setLineDash(dash);cc.stroke()});
    cc.beginPath();ss.forEach((v,i)=>{const y=S(v.soc.reduce((a,b)=>a+b,0)/4);i?cc.lineTo(X(i),y):cc.moveTo(X(i),y)});cc.strokeStyle=colors.soc;cc.lineWidth=1.7;cc.setLineDash([4,3]);cc.stroke();cc.setLineDash([]);
    const x=X(step);cc.beginPath();cc.moveTo(x,T);cc.lineTo(x,B);cc.strokeStyle='#1e475c';cc.lineWidth=1;cc.stroke();
    let entries=[['Tải',colors.load],['PV',colors.pv],['Lưới',colors.grid],['SOC TB',colors.soc]],xx=L+5;entries.forEach(([txt,col])=>{cc.fillStyle=col;cc.fillRect(xx,T+3,12,2);cc.fillStyle='#536c7d';cc.textAlign='left';cc.fillText(txt,xx+17,T+7);xx+=txt==='SOC TB'?85:65});
  }
  canvas.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,yaw,pitch};canvas.setPointerCapture(e.pointerId)});
  canvas.addEventListener('pointermove',e=>{if(!drag)return;yaw=drag.yaw+(e.clientX-drag.x)*.006;pitch=Math.min(1.1,Math.max(.25,drag.pitch+(e.clientY-drag.y)*.004));drawScene(performance.now())});
  canvas.addEventListener('pointerup',()=>drag=null);
  canvas.addEventListener('wheel',e=>{e.preventDefault();zoom=Math.max(.65,Math.min(1.45,zoom-e.deltaY*.001));drawScene(performance.now())},{passive:false});
  chart.addEventListener('pointerdown',e=>{const r=chart.getBoundingClientRect();step=Math.max(0,Math.min(95,Math.round((e.clientX-r.left-43)/(CW-84)*95)));updateStep()});
  window.addEventListener('resize',resize);
  function animate(now){if(running&&now-lastFrame>360){step=(step+1)%96;lastFrame=now;updateStep()}if(now-tick>45){drawScene(now);tick=now}requestAnimationFrame(animate)}
  updateAll();resize();requestAnimationFrame(animate);
})();
