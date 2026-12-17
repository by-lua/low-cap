import React from "react";
import {useCurrentFrame} from "remotion";
import {C, FONT, useTema} from "../theme";
import {enter, prog, pulse} from "./anim";
import {Chip, IconCard, Line} from "./prims";

type P = Record<string, any>;
const FPS = 30;
const q = (s: number) => Math.round(s * FPS);

/** CARDS: 2–4 cartões com ícone (ex.: os elementos do nicho). params: itens[{icone,rotulo,sub}], ciclo (acende um a um), foco[] */
export const Cards: React.FC<{p: P; dur: number}> = ({p, dur}) => {
  const f = useCurrentFrame();
  const itens: P[] = p.itens ?? [];
  const n = itens.length;
  const grade = n === 4;
  const size = grade ? 290 : n === 3 ? 270 : 300;
  const pos = itens.map((_, i) => (grade ? {x: 540 + (i % 2 === 0 ? -190 : 190), y: 700 + Math.floor(i / 2) * 430} : {x: 540 + (i - (n - 1) / 2) * (size + 50), y: 900}));
  const ini = q(0.35 + 0.15 * n); // depois que todos entraram
  const slot = Math.max(q(0.5), Math.floor((q(dur) - ini - q(0.6)) / Math.max(1, n)));
  const ativoIdx = p.ciclo ? Math.floor((f - ini) / slot) : -1;
  return (
    <>
      {itens.map((it, i) => (
        <IconCard key={i} x={pos[i].x} y={pos[i].y} size={size} icone={it.icone} rotulo={it.rotulo} sub={it.sub} delay={q(0.3) + i * 6} ativo={p.ciclo ? ativoIdx === i : (p.foco ?? []).includes(i)} apagado={p.ciclo && ativoIdx >= 0 && ativoIdx !== i && ativoIdx < n} />
      ))}
    </>
  );
};

/** BARRAS: comparação vertical com uma barra em foco. params: itens[{r,v}], foco, unidade, nota */
export const Barras: React.FC<{p: P; dur: number}> = ({p}) => {
  const f = useCurrentFrame();
  const t = useTema();
  const itens: P[] = p.itens ?? [];
  const max = Math.max(...itens.map((i) => i.v));
  const base = 1260, hMax = 560, w = 150, gap = 56;
  const x0 = 540 - ((itens.length * w + (itens.length - 1) * gap) / 2);
  return (
    <>
      <svg width={1080} height={1920} style={{position: "absolute", left: 0, top: 0}}>
        <line <projeto-isolado>={x0 - 30} y1={base} x2={x0 + itens.length * (w + gap) - gap + 30} y2={base} stroke="rgba(255,255,255,0.6)" strokeWidth={3} />
      </svg>
      {itens.map((it, i) => {
        const g = prog(f, q(0.3) + i * 7, 20);
        const h = (it.v / max) * hMax * g;
        const foco = i === p.foco;
        const x = x0 + i * (w + gap);
        const a = enter(f, q(0.3) + i * 7 + 14, 8, 6);
        return (
          <React.Fragment key={i}>
            <div style={{position: "absolute", left: x, top: base - h, width: w, height: h, borderRadius: 18, background: foco ? t.accent : "rgba(255,255,255,0.14)", border: `3px solid ${foco ? t.accent : "rgba(255,255,255,0.7)"}`, boxShadow: foco ? `0 0 ${24 + 14 * pulse(f)}px ${t.accent}66` : "none"}} />
            <div style={{position: "absolute", left: x, top: base - h - 64, width: w, textAlign: "center", fontFamily: FONT.display, fontWeight: 700, fontSize: 48, color: foco ? t.accent : C.white, opacity: a.opacity}}>{Math.round(it.v * g)}</div>
            <div style={{position: "absolute", left: x - 20, top: base + 26, width: w + 40, textAlign: "center", fontFamily: FONT.ui, fontWeight: 700, fontSize: 34, color: foco ? C.white : C.gray}}>{it.r}</div>
          </React.Fragment>
        );
      })}
      {p.unidad ? <div style={{position: "absolute", left: 0, width: 1080, top: base + 84, textAlign: "center", fontFamily: FONT.ui, fontWeight: 500, fontSize: 28, color: C.gray}}>{p.unidad}</div> : null}
      {p.nota ? <Chip x={540} y={560} texto={p.nota} ativo delay={q(1.6)} size={38} /> : null}
    </>
  );
};

/** LINHA DO TEMPO: nós que se ligam (ex.: Abraão → Davi → Jesus) + ícone no fim. params: nos[{r}], icone, nota */
export const LinhaTempo: React.FC<{p: P; dur: number}> = ({p}) => {
  const f = useCurrentFrame();
  const t = useTema();
  const nos: P[] = p.nos ?? [];
  const x0 = 190, <projeto-isolado> = 890, y = 1010;
  const xs = nos.map((_, i) => x0 + (i * (<projeto-isolado> - x0)) / Math.max(1, nos.length - 1));
  return (
    <>
      {xs.slice(0, -1).map((x, i) => <Line key={i} <projeto-isolado>={x} y1={y} x2={xs[i + 1]} y2={y} delay={q(0.5) + i * 14} dur={14} ativo={i === xs.length - 2} />)}
      {xs.map((x, i) => {
        const a = enter(f, q(0.4) + i * 14, 9, 10);
        const ult = i === xs.length - 1;
        return (
          <React.Fragment key={i}>
            <div style={{position: "absolute", left: x - (ult ? 26 : 18), top: y - (ult ? 26 : 18), width: ult ? 52 : 36, height: ult ? 52 : 36, borderRadius: 99, border: `3px solid ${ult ? t.accent : "#fff"}`, background: ult ? t.accent : "#050505", opacity: a.opacity, boxShadow: ult ? `0 0 ${22 + 12 * pulse(f)}px ${t.accent}88` : "none"}} />
            <div style={{position: "absolute", left: x - 120, top: y + 48, width: 240, textAlign: "center", fontFamily: FONT.ui, fontWeight: 700, fontSize: 36, color: ult ? t.accent : C.white, opacity: a.opacity}}>{nos[i].r}</div>
          </React.Fragment>
        );
      })}
      {p.icone ? <IconCard x={540} y={690} size={230} icone={p.icone} ativo delay={q(0.4) + nos.length * 14} /> : null}
      {p.nota ? <Chip x={540} y={1250} texto={p.nota} delay={q(0.4) + nos.length * 14 + 8} size={36} /> : null}
    </>
  );
};

/** CHIPS: ícone grande + pílulas que entram em sequência (ex.: elementos do nicho). params: icone, itens[str], nota */
export const Chips: React.FC<{p: P; dur: number}> = ({p}) => {
  const itens: string[] = p.itens ?? [];
  return (
    <>
      <IconCard x={540} y={690} size={240} icone={p.icone ?? "star"} ativo delay={q(0.3)} />
      {itens.map((s, i) => <Chip key={i} x={540} y={950 + i * 104} texto={s} delay={q(0.9) + i * 12} />)}
      {p.nota ? <Chip x={540} y={950 + itens.length * 104 + 14} texto={p.nota} ativo delay={q(0.9) + itens.length * 12 + 6} size={34} /> : null}
    </>
  );
};

/** PONTOS: N pontos que acendem em fila + número final. params: n, icone, legenda */
export const Pontos: React.FC<{p: P; dur: number}> = ({p}) => {
  const f = useCurrentFrame();
  const t = useTema();
  const n = p.n ?? 7;
  const step = 70, x0 = 540 - ((n - 1) * step) / 2;
  const acesos = Math.min(n, Math.max(0, Math.floor((f - q(1.0)) / 9) + 1));
  const fim = enter(f, q(1.0) + n * 9 + 6, 10, 12);
  return (
    <>
      <IconCard x={540} y={720} size={230} icone={p.icone ?? "sun"} ativo delay={q(0.3)} />
      {Array.from({length: n}).map((_, i) => {
        const on = i < acesos;
        const a = enter(f, q(0.6) + i * 3, 8, 8);
        return <div key={i} style={{position: "absolute", left: x0 + i * step - 20, top: 1010 - 20, width: 40, height: 40, borderRadius: 99, border: `3px solid ${on ? t.accent : "rgba(255,255,255,0.55)"}`, background: on ? t.accent : "transparent", boxShadow: on ? `0 0 22px ${t.accent}99` : "none", opacity: a.opacity}} />;
      })}
      <div style={{position: "absolute", left: 0, width: 1080, top: 1090, textAlign: "center", fontFamily: FONT.display, fontWeight: 700, fontSize: 150, color: t.accent, opacity: fim.opacity, translate: fim.translate}}>{n}</div>
      {p.legenda ? <div style={{position: "absolute", left: 0, width: 1080, top: 1270, textAlign: "center", fontFamily: FONT.ui, fontWeight: 600, fontSize: 38, color: C.white, opacity: fim.opacity}}>{p.legenda}</div> : null}
    </>
  );
};

/** CONVERGE: várias fontes ligadas a um centro (ex.: 4 olhares → uma pessoa). params: fontes[{icone,rotulo}], centro{icone,rotulo} */
export const Converge: React.FC<{p: P; dur: number}> = ({p}) => {
  const f = useCurrentFrame();
  const fontes: P[] = p.fontes ?? [];
  const n = fontes.length;
  const size = 190;
  const xs = fontes.map((_, i) => 540 + (i - (n - 1) / 2) * 235);
  const cy = 1180;
  return (
    <>
      {xs.map((x, i) => <Line key={i} <projeto-isolado>={x} y1={640 + size / 2 + 62} x2={540} y2={cy - 150} delay={q(0.4) + n * 8 + i * 8} dur={18} ativo />)}
      {fontes.map((it, i) => <IconCard key={i} x={xs[i]} y={640} size={size} icone={it.icone} rotulo={it.rotulo} delay={q(0.3) + i * 8} />)}
      <IconCard x={540} y={cy} size={260} icone={p.centro?.icone ?? "cross"} rotulo={p.centro?.rotulo} ativo delay={q(0.4) + n * 8 + n * 8 + 8} />
    </>
  );
};

/** NÚMERO: contagem grande + ícone + legenda. params: n, icone, legenda */
export const Numero: React.FC<{p: P; dur: number}> = ({p}) => {
  const f = useCurrentFrame();
  const t = useTema();
  const g = prog(f, q(0.5), 28);
  return (
    <>
      <IconCard x={540} y={720} size={230} icone={p.icone ?? "book"} ativo delay={q(0.2)} />
      <div style={{position: "absolute", left: 0, width: 1080, top: 940, textAlign: "center", fontFamily: FONT.display, fontWeight: 700, fontSize: 280, lineHeight: 1, color: t.accent}}>{Math.round((p.n ?? 0) * g)}</div>
      {p.legenda ? <div style={{position: "absolute", left: 0, width: 1080, top: 1250, textAlign: "center", fontFamily: FONT.ui, fontWeight: 700, fontSize: 46, color: C.white, opacity: enter(f, q(1.0), 10, 10).opacity}}>{p.legenda}</div> : null}
    </>
  );
};

/** FLUXO: A → B com estado (ex.: antes → depois). params: de{icone,rotulo}, para{icone,rotulo,ativo}, rotuloSeta */
export const Fluxo: React.FC<{p: P; dur: number}> = ({p}) => (
  <>
    <IconCard x={290} y={900} size={250} icone={p.de?.icone ?? "file"} rotulo={p.de?.rotulo} delay={q(0.3)} />
    <Line <projeto-isolado>={430} y1={900} x2={650} y2={900} delay={q(0.9)} dur={14} ativo />
    <IconCard x={790} y={900} size={250} icone={p.para?.icone ?? "check"} rotulo={p.para?.rotulo} ativo delay={q(1.3)} />
    {p.rotuloSeta ? <Chip x={540} y={800} texto={p.rotuloSeta} delay={q(1.1)} size={32} /> : null}
  </>
);

export const SCENE_TYPES: Record<string, React.FC<{p: P; dur: number}>> = {cards: Cards, barras: Barras, linha_tempo: LinhaTempo, chips: Chips, pontos: Pontos, converge: Converge, numero: Numero, fluxo: Fluxo};
