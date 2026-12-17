import React from "react";
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame} from "remotion";
import {Fonts} from "./fonts";
import {CaptionPhrases, type TimedWord} from "./components/CaptionPhrases";
import {Headline} from "./kit/prims";
import {SCENE_TYPES} from "./kit/scenes";
import {DEFAULT_TEMA, FPS, TemaCtx, XFADE, type Tema} from "./theme";

export type CenaPronta = {id: string; tipo: string; titulo: string; params: Record<string, any>; dur: number; speechAt: number; timed: TimedWord[]; voiced: boolean};
export type MainProps = {tema?: Tema; cenas?: CenaPronta[]};

export const starts = (cenas: CenaPronta[]) => {
  const out: number[] = []; let acc = 0;
  cenas.forEach((c, i) => { out.push(acc); acc += Math.round(c.dur * FPS) - (i < cenas.length - 1 ? XFADE : 0); });
  return out;
};
export const totalFrames = (cenas: CenaPronta[]) => { const st = starts(cenas); const l = cenas[cenas.length - 1]; return st[st.length - 1] + Math.round(l.dur * FPS); };

const Cena: React.FC<{c: CenaPronta; first: boolean; last: boolean}> = ({c, first, last}) => {
  const f = useCurrentFrame();
  const total = Math.round(c.dur * FPS);
  const fin = first ? 1 : interpolate(f, [0, XFADE], [0, 1], {extrapolateLeft: "clamp", extrapolateRight: "clamp"});
  const fout = last ? 1 : interpolate(f, [total - XFADE, total], [1, 0], {extrapolateLeft: "clamp", extrapolateRight: "clamp"});
  const Comp = SCENE_TYPES[c.tipo];
  return (
    <AbsoluteFill style={{opacity: Math.min(fin, fout)}}>
      <Headline texto={c.titulo} />
      {Comp ? <Comp p={c.params} dur={c.dur} /> : null}
      <CaptionPhrases words={c.timed} />
      {c.voiced ? <Sequence from={Math.round(c.speechAt * FPS)} layout="none"><Audio src={staticFile(`audio/${c.id}.mp3`)} /></Sequence> : null}
    </AbsoluteFill>
  );
};

export const Main: React.FC<MainProps> = ({tema = DEFAULT_TEMA, cenas = []}) => {
  const st = starts(cenas);
  return (
    <TemaCtx.Provider value={tema}>
      <AbsoluteFill style={{backgroundColor: "#050505"}}>
        <Fonts />
        {cenas.map((c, i) => (
          <Sequence key={c.id} from={st[i]} durationInFrames={Math.round(c.dur * FPS)} layout="none">
            <Cena c={c} first={i === 0} last={i === cenas.length - 1} />
          </Sequence>
        ))}
      </AbsoluteFill>
    </TemaCtx.Provider>
  );
};
