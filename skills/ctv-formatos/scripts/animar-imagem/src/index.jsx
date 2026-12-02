import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,staticFile,useCurrentFrame,interpolate,getInputProps} from 'remotion';
// Formato "imagem animada" (4:5, 1080x1350): BASE = peça pronta do GPT sem botão/seta/valor; por código só o CTA anima
// (regra de 14/11/2026). Headline/nota/selo/páginas ficam na base, parados; sem zoom de fundo.
// Props (JSON): price, cta, arrow, arrowX, arrowY, sec, zoomEnd (default 1 = parado), ring{left,top,width,height}, badgePos('bl'|'tr'|'tl'), ctaBottom(px da base do botao ate a borda de baixo; padrao 118 = >=8% regra 14/11), badgeFont, title(texto grande branco com contorno preto, estatico; so quando a base nao traz titulo), titleBottom(px), badgeTop/badgeRight (só tr, px), layout('pill'|'ring')
const P={price:'Desde $7.900',cta:'RECIBIR AHORA',arrow:true,arrowX:720,arrowY:1000,sec:7.2,zoomEnd:1,badgePos:'bl',layout:'pill',ring:null,...getInputProps()};
// canvas '9x16' (regra de 22/11/2026): base JÁ RECRIADA em 1080x1920 com o essencial na zona segura 4:5 central (y 285-1635); o CTA continua posicionado como na arte 4:5 e é deslocado OFF px para baixo
const FPS=30, W=1080, H=(P.canvas==='9x16'?1920:1350), OFF=(P.canvas==='9x16'?285:0), DUR=Math.round(P.sec*FPS);
const Arrow=({x,y})=>{const f=useCurrentFrame();const b=14*Math.abs(Math.sin(f/30*Math.PI*1.6));
  return <svg width="120" height="120" viewBox="0 0 100 100" style={{position:'absolute',left:x,top:y+b}}><path d="M38 6 H62 V50 H84 L50 92 L16 50 H38 Z" fill="#e8141c" stroke="#fff" strokeWidth="4" strokeLinejoin="round"/></svg>;};
const Hand=({tap})=><svg width="58" height="58" viewBox="0 0 64 64" style={{transform:`scale(${tap})`}}><circle cx="32" cy="32" r="30" fill="#fff" opacity=".25"/><path d="M22 10 L22 40 L29 34 L34 47 L40 45 L35 32 L45 32 Z" fill="#fff" stroke="#222" strokeWidth="2.5" strokeLinejoin="round"/></svg>;
const Ad=()=>{
  const f=useCurrentFrame();
  const zoom=interpolate(f,[0,DUR],[1,P.zoomEnd]);
  const pulse=1+0.06*Math.sin(f/30*Math.PI*2*1.1);
  const ringA=0.5+0.5*Math.sin(f/30*Math.PI*2*1.1);
  const tap=1+0.14*Math.max(0,Math.sin(f/30*Math.PI*2*1.1));
  const badge=P.badgePos==='tr'?{top:P.badgeTop??16,right:P.badgeRight??16,transformOrigin:'100% 0%'}:P.badgePos==='tl'?{top:P.badgeTop??16,left:P.badgeLeft??16,transformOrigin:'0% 0%'}:{left:40,bottom:160,transformOrigin:'0% 100%'};
  return <AbsoluteFill style={{backgroundColor:'#000',overflow:'hidden'}}>
   <AbsoluteFill style={{transform:`scale(${zoom})`,transformOrigin:'50% 55%'}}>
     <Img src={staticFile('base.png')} style={{width:W,height:H}}/>
     <div style={{position:'absolute',left:0,top:OFF,width:W,height:1350}}>
     {P.layout==='ring' && P.ring && <div style={{position:'absolute',...P.ring,borderRadius:70,border:'6px solid #fff',opacity:0.35+0.55*ringA,transform:`scale(${1+0.05*ringA})`,boxShadow:'0 0 28px 6px rgba(255,214,0,.55)'}}/>}
     {P.layout==='ring' && P.arrow && <Arrow x={P.arrowX} y={P.arrowY}/>}
     </div>
   </AbsoluteFill>
   <div style={{position:'absolute',left:0,top:OFF,width:W,height:1350}}>
   {P.title && <div style={{position:'absolute',left:0,right:0,bottom:P.titleBottom??250,textAlign:'center',color:'#fff',fontFamily:'Arial',fontWeight:900,fontSize:P.titleSize??76,letterSpacing:1,WebkitTextStroke:'10px #000',paintOrder:'stroke fill',textShadow:'0 4px 10px rgba(0,0,0,.5)'}}>{P.title}</div>}
   {P.price && <div style={{position:'absolute',...badge,background:'#17a84b',color:'#fff',fontFamily:'Arial',fontWeight:800,fontSize:(P.badgePos==='tr'||P.badgePos==='tl')?(P.badgeFont??46):56,padding:(P.badgePos==='tr'||P.badgePos==='tl')?'12px 32px':'14px 42px',borderRadius:60,boxShadow:'0 4px 14px rgba(0,0,0,.4)',transform:`scale(${pulse})`}}>{P.price}</div>}
   {P.layout==='pill' && P.arrow && <Arrow x={P.arrowX} y={P.arrowY}/>}
   {P.layout==='pill' && P.cta && <div style={{position:'absolute',left:110,bottom:P.ctaBottom??118,width:860,height:104,borderRadius:56,background:'#d8121c',border:'5px solid #fff',boxShadow:'0 6px 18px rgba(0,0,0,.45)',display:'flex',alignItems:'center',justifyContent:'space-between',padding:'0 38px 0 52px',boxSizing:'border-box',transform:`scale(${pulse})`,transformOrigin:'50% 100%'}}>
     <span style={{color:'#fff',fontFamily:'Arial',fontWeight:800,fontSize:50,letterSpacing:1}}>{P.cta}</span><Hand tap={tap}/></div>}
   </div>
  </AbsoluteFill>;};
const Root=()=> <Composition id="Anim" component={Ad} width={W} height={H} fps={FPS} durationInFrames={DUR}/>;
registerRoot(Root);
