import React, {useMemo} from "react";
import {useCurrentFrame, useVideoConfig} from "remotion";
import {C, SAFE} from "../theme";

export type TimedWord = {w: string; from: number; to: number};
type Group = {words: TimedWord[]; from: number; to: number};

const MAX_WORDS = 5;
const MAX_CHARS = 30;
const ENDS = /[.,:;?!]$/;

/** Agrupa as palavras em frases curtas: quebra na pontuação, em 5 palavras ou ~30 letras. */
export const groupWords = (words: TimedWord[]): Group[] => {
  const groups: TimedWord[][] = [];
  let cur: TimedWord[] = [];
  const chars = (g: TimedWord[]) => g.map((x) => x.w).join(" ").length;
  for (const w of words) {
    if (cur.length && (cur.length >= MAX_WORDS || chars([...cur, w]) > MAX_CHARS)) {
      groups.push(cur);
      cur = [];
    }
    cur.push(w);
    if (ENDS.test(w.w)) {
      groups.push(cur);
      cur = [];
    }
  }
  if (cur.length) groups.push(cur);
  // sobra de 1 palavra junta com a frase anterior se couber
  for (let i = groups.length - 1; i > 0; i--) {
    if (groups[i].length === 1 && chars([...groups[i - 1], ...groups[i]]) <= MAX_CHARS + 8) {
      groups[i - 1] = [...groups[i - 1], ...groups[i]];
      groups.splice(i, 1);
    }
  }
  return groups.map((g) => ({words: g, from: g[0].from, to: g[g.length - 1].to}));
};

const FADE = 3 / 30;

/**
 * Legenda em frases (karaokê): a frase inteira fica na tela enquanto é dita;
 * a palavra falada agora fica verde, as já ditas brancas e as que faltam em cinza.
 */
export const CaptionPhrases: React.FC<{words: TimedWord[]}> = ({words}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const groups = useMemo(() => groupWords(words), [words]);
  const idx = groups.findIndex((g, i) => {
    const start = g.from - 0.08;
    const next = groups[i + 1]?.from ?? Infinity;
    const end = Math.min(g.to + 0.35, next - 0.02);
    return t >= start && t < end;
  });
  if (idx < 0) return null;
  const g = groups[idx];
  const start = g.from - 0.08;
  const next = groups[idx + 1]?.from ?? Infinity;
  const end = Math.min(g.to + 0.35, next - 0.02);
  const opacity = Math.max(0, Math.min(1, (t - start) / FADE, (end - t) / FADE));
  return (
    <div
      style={{
        position: "absolute",
        top: SAFE.captionTop - 20,
        left: SAFE.x - 20,
        right: SAFE.x - 20,
        textAlign: "center",
        fontFamily: "'Inter', sans-serif",
        fontWeight: 800,
        fontSize: 54,
        lineHeight: 1.18,
        letterSpacing: "-0.01em",
        opacity,
      }}
    >
      {g.words.map((w, i) => {
        const nextFrom = g.words[i + 1]?.from ?? w.to + 0.25;
        const spoken = t >= w.from;
        const current = t >= w.from && t < nextFrom;
        return (
          <span
            key={i}
            style={{
              color: current ? C.green : spoken ? C.white : "rgba(255,255,255,0.42)",
              marginRight: i < g.words.length - 1 ? "0.28em" : 0,
              display: "inline-block",
            }}
          >
            {w.w}
          </span>
        );
      })}
    </div>
  );
};
