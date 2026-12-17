// Cola uma imagem no campo de mensagem (sobe sozinha e fica na conversa), sem abrir seletor de arquivo.
// Uso: trocar __B64__ pelo base64 de um JPG (<=1 MB, 720px de largura) e rodar:
//   cat colar-imagem.js | agent-browser --session muse eval --stdin
(async()=>{const b=atob("__B64__");const u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
const f=new File([u],"ref.jpg",{type:"image/jpeg"});const dt=new DataTransfer();dt.items.add(f);
const t=[...document.querySelectorAll('textarea')].find(x=>(x.placeholder||'').trim()==='Mensagem')||document.querySelector('textarea,[contenteditable="true"],[role=textbox]');t.focus();
t.dispatchEvent(new ClipboardEvent("paste",{clipboardData:dt,bubbles:true,cancelable:true}));return "colado em "+t.tagName;})()
