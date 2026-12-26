"""Genera prueba/index.html a partir de index.html (o de otro archivo fuente).
La página de prueba usa sus propios datos (no toca los de la app real),
arranca con datos de ejemplo y muestra una franja de "Modo prueba".
Uso: python3 herramientas/hacer-prueba.py [fuente.html]"""
import sys, pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent
fuente = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else raiz / 'index.html'
h = fuente.read_text(encoding='utf-8')
def r(a, b):
    global h
    assert h.count(a) == 1, a[:60]
    h = h.replace(a, b)
# los archivos (logo, fuentes, imágenes) se toman de la carpeta de la app
r('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../">')
r('<title>Baddies Studio · Agenda</title>', '<title>PRUEBA · Baddies Agenda</title>')
r('<link rel="manifest" href="manifest.json">\n', '')
r('<header>', '<div style="position:sticky;top:0;z-index:20;background:#3A1E2A;color:#fff;text-align:center;font:700 13px Quicksand,sans-serif;padding:calc(env(safe-area-inset-top) + 6px) 8px 6px">MODO PRUEBA · datos de ejemplo · <a href="#" id="reiniciarPrueba" style="color:#E3C6D3">reiniciar</a></div>\n<header>')
# datos separados de la app real
r("const CLAVE = 'baddies-agenda-v1';", "const CLAVE = 'baddies-prueba-v1';")
r("indexedDB.open('baddies-imagenes',1)", "indexedDB.open('baddies-prueba-imagenes',1)")
# sin service worker propio
r("if('serviceWorker' in navigator){ try{ navigator.serviceWorker.register('sw.js').catch(()=>{}); }catch(e){} }", "")
# datos de ejemplo la primera vez
r("cargar(); render();", r"""function datosEjemplo(){
  const d=datosIniciales(); const dur=[120,60,105,90,45,30,75], pre=[450,280,400,350,180,100,250];
  d.servicios.forEach((s,i)=>{ s.duracion=dur[i]; s.precio=pre[i]; });
  d.lealtad.beneficio='50% en tu siguiente servicio';
  const nombres=[['Lupita Ramírez','5511112222'],['Sofía Hernández','5533334444'],['Valeria Cruz','5555556666'],['Mariana López','5577778888'],['Daniela Torres','']];
  d.clientas=nombres.map(([n,t],i)=>({id:'e'+i,nombre:n,tel:t,notas:i===0?'Le gustan las uñas largas almendradas':''}));
  const hoy=new Date(); const f=k=>{ const x=new Date(hoy); x.setDate(x.getDate()+k); return fISO(x); };
  const S=i=>d.servicios[i].id; let n=0;
  const cita=(k,hora,cl,sv,estado)=>d.citas.push({id:'c'+(n++),clientaId:'e'+cl,fecha:f(k),hora,servicios:[S(sv)],duracion:dur[sv],monto:estado==='completada'||estado==='agendada'?pre[sv]:'',anticipo:'',estado,notas:'',imagenes:[]});
  for(let i=1;i<=4;i++) cita(-7*i,'11:00',0,1,'completada');
  cita(-10,'13:00',1,0,'completada'); cita(-12,'16:00',2,3,'completada'); cita(-5,'10:00',3,4,'noasistio');
  cita(-3,'12:00',1,5,'completada'); cita(-2,'17:00',4,2,'cancelada');
  cita(0,'10:00',0,1,'agendada'); cita(0,'12:00',1,0,'agendada'); cita(0,'15:00',2,6,'agendada');
  cita(1,'11:00',3,3,'agendada'); cita(2,'10:00',4,0,'agendada'); cita(2,'13:00',2,1,'agendada'); cita(2,'15:00',1,2,'agendada');
  cita(4,'16:00',0,4,'agendada');
  return d;
}
try{ if(!localStorage.getItem(CLAVE)){ D=datosEjemplo(); localStorage.setItem(CLAVE, JSON.stringify(D)); } }catch(e){}
document.getElementById('reiniciarPrueba').addEventListener('click',e=>{ e.preventDefault(); D=datosEjemplo(); guardar(); diaSel=fISO(new Date()); tab='agenda'; render(); aviso('Datos de ejemplo reiniciados'); });
cargar(); render();""")
(raiz / 'prueba').mkdir(exist_ok=True)
(raiz / 'prueba' / 'index.html').write_text(h, encoding='utf-8')
print('prueba/index.html generado desde', fuente.name)
