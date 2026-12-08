import React from "react";
import {Composition, Folder, staticFile} from "remotion";
import {Main, SceneOnly, type MainProps} from "./Main";
import {SCENES, FPS, TOTAL_FRAMES, scenesWithVoice, totalFrames, type VoiceData} from "./timeline";

/** Lê dur.json + mN.json de audio/<voz>/ e monta as cenas com o tempo real. */
const loadVoice = async ({props}: {props: MainProps}) => {
  const voice = props.voice;
  if (!voice) return {durationInFrames: TOTAL_FRAMES, props};
  const dur = await (await fetch(staticFile(`audio/${voice}/dur.json`))).json();
  const data: VoiceData = {};
  for (const id of Object.keys(dur)) {
    const words = await (await fetch(staticFile(`audio/${voice}/${id}.json`))).json();
    data[id] = {dur: dur[id], words};
  }
  const scenes = scenesWithVoice(data);
  return {durationInFrames: totalFrames(scenes), props: {...props, scenes}};
};

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Madrugada" component={Main} durationInFrames={TOTAL_FRAMES} fps={FPS} width={1080} height={1920} />
    <Composition
      id="MadrugadaVoz"
      component={Main}
      defaultProps={{voice: "dani"} as MainProps}
      calculateMetadata={loadVoice}
      durationInFrames={TOTAL_FRAMES}
      fps={FPS}
      width={1080}
      height={1920}
    />
    <Folder name="Cenas">
      {SCENES.map((s) => (
        <Composition
          key={s.id}
          id={s.id}
          component={SceneOnly}
          defaultProps={{id: s.id}}
          durationInFrames={Math.round(s.dur * FPS)}
          fps={FPS}
          width={1080}
          height={1920}
        />
      ))}
    </Folder>
  </>
);
