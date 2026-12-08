import React from "react";
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame} from "remotion";
import {Fonts} from "./fonts";
import {CaptionPhrases} from "./components/CaptionPhrases";
import {SCENE_COMPONENTS} from "./scenes.exemplo";
import {SCENES, XFADE, FPS, timedFor, starts, type SceneDef} from "./timeline";

export type MainProps = {voice?: string; scenes?: SceneDef[]};

/** Cena + legenda, com crossfade curto (~0,3 s) na entrada e na saída. */
export const SceneWithCaption: React.FC<{scene: SceneDef; first?: boolean; last?: boolean; voice?: string}> = ({
  scene,
  first,
  last,
  voice,
}) => {
  const frame = useCurrentFrame();
  const total = Math.round(scene.dur * FPS);
  const fin = first ? 1 : interpolate(frame, [0, XFADE], [0, 1], {extrapolateLeft: "clamp", extrapolateRight: "clamp"});
  const fout = last ? 1 : interpolate(frame, [total - XFADE, total], [1, 0], {extrapolateLeft: "clamp", extrapolateRight: "clamp"});
  const Comp = SCENE_COMPONENTS[scene.id];
  return (
    <AbsoluteFill style={{opacity: Math.min(fin, fout)}}>
      <Comp />
      <CaptionPhrases words={timedFor(scene)} />
      {voice && scene.voiced ? (
        <Sequence from={Math.round(scene.speechAt * FPS)} layout="none">
          <Audio src={staticFile(`audio/${voice}/${scene.id}.mp3`)} />
        </Sequence>
      ) : null}
    </AbsoluteFill>
  );
};

export const Main: React.FC<MainProps> = ({voice, scenes = SCENES}) => {
  const st = starts(scenes);
  return (
    <AbsoluteFill style={{backgroundColor: "#050505"}}>
      <Fonts />
      {scenes.map((s, i) => (
        <Sequence key={s.id} from={st[i]} durationInFrames={Math.round(s.dur * FPS)} layout="none">
          <SceneWithCaption scene={s} first={i === 0} last={i === scenes.length - 1} voice={voice} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

/** Uma cena sozinha (para a grade de quadros e para ajuste fino). */
export const SceneOnly: React.FC<{id: string}> = ({id}) => {
  const scene = SCENES.find((s) => s.id === id)!;
  return (
    <AbsoluteFill style={{backgroundColor: "#050505"}}>
      <Fonts />
      <SceneWithCaption scene={scene} first last />
    </AbsoluteFill>
  );
};
