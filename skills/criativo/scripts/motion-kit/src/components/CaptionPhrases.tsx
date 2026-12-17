import React, {useMemo} from "react";
import {useCurrentFrame, useVideoConfig} from "remotion";
import {C, SAFE, useTema} from "../theme";

export type TimedWord = {w: string; from: number; to: number};
type Group = {words: TimedWord[]; from: number; to: number};
const MAX_WORDS = 5, MAX_CHARS = 30, ENDS = /[.,:;?!]$/, FADE = 3 / 30;

/** Frases curtas: quebra na pontuação, em 5 palavras ou ~30 letras. */
export const groupWords = (words: TimedWord[]): Group[] => {
  const groups: TimedWord[][] = [];
  let cur: TimedWord[] = [];
  const chars = (g: TimedWord[]) => g.map((x) => x.w).join(" ").length;
  for (const w of words) {
    if (cur.length && (cur.length >= MAX_WORDS || chars([...cur, w]) > MAX_CHARS)) { groups.push(cur); cur = []; }
    cur.push(w);
    if (ENDS.test(w.w)) { groups.push(cur); cur = []; }
  }
  if (cur.length) groups.push(cur);
  for (let i = groups.length - 1; i > 0; i--) {
    if (groups[i].length === 1 && chars([...groups[i - 1], ...groups[i]]) <= MAX_CHARS + 8) { groups[i - 1] = [...groups[i - 1], ...groups[i]]; groups.splice(i, 1); }
  }
  return groups.map((g) => ({words: g, from: g[0].from, to: g[g.length - 1].to}));
};

/** Legenda em frases (karaokê): frase inteira na tela; palavra falada agora no ACENTO da oferta, já ditas em branco, as que faltam a 42%. */
export const CaptionPhrases: React.FC<{words: TimedWord[]}> = ({words}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const tema = useTema();
  const t = frame / fps;
  const groups = useMemo(() => groupWords(words), [words]);
  const idx = groups.findIndex((g, i) => { const s = g.from - 0.08, nx = groups[i + 1]?.from ?? Infinity, e = Math.min(g.to + 0.35, nx - 0.02); return t >= s && t < e; });
  if (idx < 0) return null;
  const g = groups[idx], start = g.from - 0.08, next = groups[idx + 1]?.from ?? Infinity, end = Math.min(g.to + 0.35, next - 0.02);
  const opacity = Math.max(0, Math.min(1, (t - start) / FADE, (end - t) / FADE));
  return (
    <div style={{position: "absolute", top: SAFE.captionTop - 20, left: SAFE.x - 20, right: SAFE.x - 20, textAlign: "center", fontFamily: "'Inter', sans-serif", fontWeight: 800, fontSize: 54, lineHeight: 1.18, letterSpacing: "-0.01em", opacity}}>
      {g.words.map((w, i) => {
        const nf = g.words[i + 1]?.from ?? w.to + 0.25, spoken = t >= w.from, current = t >= w.from && t < nf;
        return <span key={i} style={{color: current ? tema.accent : spoken ? C.white : C.dim, marginRight: i < g.words.length - 1 ? "0.28em" : 0, display: "inline-block"}}>{w.w}</span>;
      })}
    </div>
  );
};
