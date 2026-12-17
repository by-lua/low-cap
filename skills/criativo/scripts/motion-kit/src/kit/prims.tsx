import React from "react";
import {useCurrentFrame} from "remotion";
import {C, FONT, SAFE, useTema} from "../theme";
import {enter, prog, pulse} from "./anim";
import {Icon} from "./icons";

/** Título pequeno no topo, centralizado; **palavra** entre asteriscos fica no acento. */
export const Headline: React.FC<{texto: string; delay?: number}> = ({texto, delay = 0}) => {
  const f = useCurrentFrame();
  const t = useTema();
  const a = enter(f, delay, 9, 8);
  const partes = texto.split(/(\*\*[^*]+\*\*)/g).filter(Boolean);
  return (
    <div style={{position: "absolute", top: SAFE.headlineTop, left: (1080 - SAFE.headlineMax) / 2, width: SAFE.headlineMax, textAlign: "center", fontFamily: FONT.display, fontWeight: 700, fontSize: 58, lineHeight: 1.14, letterSpacing: "-0.02em", color: C.white, opacity: a.opacity, translate: a.translate, textWrap: "balance"} as React.CSSProperties}>
      {partes.map((p, i) => (p.startsWith("**") ? <span key={i} style={{color: t.accent}}>{p.slice(2, -2)}</span> : <span key={i}>{p}</span>))}
    </div>
  );
};

/** Cartão quadrado arredondado com ícone de linha; ativo = borda e ícone no acento + brilho. */
export const IconCard: React.FC<{x: number; y: number; size?: number; icone: string; rotulo?: string; sub?: string; ativo?: boolean; apagado?: boolean; delay?: number}> = ({x, y, size = 220, icone, rotulo, sub, ativo, apagado, delay = 0}) => {
  const f = useCurrentFrame();
  const t = useTema();
  const a = enter(f, delay, 10, 18);
  const glow = ativo ? 18 + 14 * pulse(f) : 0;
  const cor = ativo ? t.accent : C.white;
  return (
    <div style={{position: "absolute", left: x - size / 2, top: y - size / 2, width: size, opacity: a.opacity * (apagado ? 0.35 : 1), translate: a.translate}}>
      <div style={{width: size, height: size, borderRadius: size * 0.22, border: `3px solid ${ativo ? t.accent : "rgba(255,255,255,0.8)"}`, background: ativo ? "rgba(255,255,255,0.05)" : "rgba(255,255,255,0.025)", display: "flex", alignItems: "center", justifyContent: "center", boxShadow: ativo ? `0 0 ${glow}px ${t.accent}77, inset 0 0 ${glow / 2}px ${t.accent}33` : "none"}}>
        <Icon name={icone} size={size * 0.5} color={cor} />
      </div>
      {rotulo ? <div style={{marginTop: 22, textAlign: "center", fontFamily: FONT.ui, fontWeight: 800, fontSize: Math.round(size * 0.19), color: ativo ? t.accent : C.white, whiteSpace: "nowrap", marginLeft: -40, marginRight: -40}}>{rotulo}</div> : null}
      {sub ? <div style={{marginTop: 6, textAlign: "center", fontFamily: FONT.ui, fontWeight: 500, fontSize: Math.round(size * 0.125), color: C.gray, whiteSpace: "nowrap", marginLeft: -40, marginRight: -40}}>{sub}</div> : null}
    </div>
  );
};

/** Pílula de texto (etiqueta). */
export const Chip: React.FC<{x: number; y: number; texto: string; ativo?: boolean; delay?: number; size?: number}> = ({x, y, texto, ativo, delay = 0, size = 40}) => {
  const f = useCurrentFrame();
  const t = useTema();
  const a = enter(f, delay, 9, 14);
  return (
    <div style={{position: "absolute", left: x, top: y, transform: "translate(-50%,-50%)", opacity: a.opacity, translate: a.translate}}>
      <div style={{fontFamily: FONT.ui, fontWeight: 700, fontSize: size, color: ativo ? "#050505" : C.white, background: ativo ? t.accent : "transparent", border: `2.5px solid ${ativo ? t.accent : "rgba(255,255,255,0.75)"}`, borderRadius: 999, padding: `${size * 0.32}px ${size * 0.9}px`, whiteSpace: "nowrap", boxShadow: ativo ? `0 0 26px ${t.accent}66` : "none"}}>{texto}</div>
    </div>
  );
};

/** Linha reta que se traça. */
export const Line: React.FC<{<projeto-isolado>: number; y1: number; x2: number; y2: number; delay?: number; dur?: number; ativo?: boolean; tracejado?: boolean}> = ({<projeto-isolado>, y1, x2, y2, delay = 0, dur = 16, ativo, tracejado}) => {
  const f = useCurrentFrame();
  const t = useTema();
  const p = prog(f, delay, dur);
  return (
    <svg width={1080} height={1920} style={{position: "absolute", left: 0, top: 0}}>
      <line <projeto-isolado>={<projeto-isolado>} y1={y1} x2={<projeto-isolado> + (x2 - <projeto-isolado>) * p} y2={y1 + (y2 - y1) * p} stroke={ativo ? t.accent : "rgba(255,255,255,0.7)"} strokeWidth={ativo ? 4 : 3} strokeLinecap="round" strokeDasharray={tracejado ? "4 12" : undefined} />
    </svg>
  );
};
