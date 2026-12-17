import React from "react";
import {Composition, staticFile} from "remotion";
import {Main, totalFrames, type CenaPronta, type MainProps} from "./Main";
import {DEFAULT_TEMA, FPS} from "./theme";

const TAIL = 0.55, SPEECH_AT = 0.3;
/** Lê public/spec.json + audio/dur.json + audio/<id>.json (tempo real de cada palavra) e monta as cenas. */
const load = async ({props}: {props: MainProps}) => {
  const spec = await (await fetch(staticFile("spec.json"))).json();
  let dur: Record<string, number> = {};
  try { dur = await (await fetch(staticFile("audio/dur.json"))).json(); } catch { /* sem voz: prévia muda */ }
  const cenas: CenaPronta[] = [];
  for (const c of spec.cenas) {
    const voiced = dur[c.id] != null;
    let words: {w: string; from: number; to: number}[] = [];
    if (voiced) words = (await (await fetch(staticFile(`audio/${c.id}.json`))).json()).map((x: any) => ({w: x.w, from: x.from + SPEECH_AT, to: x.to + SPEECH_AT}));
    else { const ws = (c.fala ?? "").split(/\s+/).filter(Boolean); const d = ws.length / 2.6; words = ws.map((w: string, i: number) => ({w, from: SPEECH_AT + (i * d) / ws.length, to: SPEECH_AT + ((i + 1) * d) / ws.length})); }
    const speech = voiced ? dur[c.id] : words.length / 2.6;
    cenas.push({id: c.id, tipo: c.tipo, titulo: c.titulo, params: c.params ?? {}, dur: Math.max(c.min ?? 3.2, SPEECH_AT + speech + TAIL), speechAt: SPEECH_AT, timed: words, voiced});
  }
  return {durationInFrames: totalFrames(cenas), props: {tema: spec.tema ?? DEFAULT_TEMA, cenas}};
};

export const RemotionRoot: React.FC = () => (
  <Composition id="Spec" component={Main} defaultProps={{} as MainProps} calculateMetadata={load} durationInFrames={300} fps={FPS} width={1080} height={1920} />
);
