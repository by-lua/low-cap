import React, {useMemo} from "react";
import {useCurrentFrame, useVideoConfig} from "remotion";
import {C, FONT, SAFE} from "../theme";

export type Cue = {
  /** início em segundos, relativo à cena */
  t: number;
  /** duração total da cue em segundos */
  d: number;
  w: string[];
};

type Word = {w: string; from: number; to: number};

/** 3 quadros de sobreposição: duas palavras chegam a se sobrepor (regra 6). */
const FADE = 2 / 30;
/** Cada palavra fica na tela até o fim do seu slot + a sobreposição. */
const flatten = (cues: Cue[]): Word[] => {
  const out: Word[] = [];
  for (const cue of cues) {
    const slot = cue.d / cue.w.length;
    cue.w.forEach((w, i) => {
      out.push({
        w,
        from: cue.t + i * slot,
        to: i === cue.w.length - 1 ? cue.t + cue.d : cue.t + (i + 1) * slot,
      });
    });
  }
  return out;
};

/**
 * Legenda do formato: **serifada RETA** (não itálica), uma palavra por vez,
 * centralizada, ~26 px em 720 de largura (≈ 39 px em 1080), a 75–77% da
 * altura, trocando a cada 0,3–0,5 s com dissolução no mesmo lugar
 * (RESUMO-DO-ESTILO, regras 1 e 6).
 */
export const Caption: React.FC<{cues: Cue[]}> = ({cues}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const words = useMemo(() => flatten(cues), [cues]);
  const t = frame / fps;

  return (
    <>
      {words.map((word, i) => {
        // fica visível até FADE depois do fim do slot: as duas palavras se
        // cruzam na dissolução, sem buraco e sem movimento.
        const start = word.from;
        const end = word.to + FADE;
        if (t < start || t >= end) return null;
        const fin = Math.min(1, (t - start) / FADE);
        const fout = Math.min(1, (end - t) / FADE);
        const opacity = Math.max(0, Math.min(fin, fout));

        return (
          <div
            key={i}
            style={{
              position: "absolute",
              top: SAFE.captionTop,
              left: SAFE.x,
              right: SAFE.x,
              textAlign: "center",
              fontFamily: FONT.serif,
              fontStyle: "normal",
              fontWeight: 400,
              fontSize: 42,
              lineHeight: 1.15,
              color: C.white,
              opacity,
              whiteSpace: "nowrap",
            }}
          >
            {word.w}
          </div>
        );
      })}
    </>
  );
};
