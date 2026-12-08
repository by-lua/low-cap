import {useEffect, useState} from "react";
import {continueRender, delayRender, staticFile} from "remotion";

type Face = {
  family: string;
  file: string;
  weight: string;
  style: string;
};

const FACES: Face[] = [
  {family: "Space Grotesk", file: "fonts/SpaceGrotesk.ttf", weight: "300 700", style: "normal"},
  {family: "Inter", file: "fonts/Inter.ttf", weight: "100 900", style: "normal"},
  {family: "JetBrains Mono", file: "fonts/JetBrainsMono.ttf", weight: "100 800", style: "normal"},
  // Legenda: serifada RETA (romana), não itálica — RESUMO-DO-ESTILO regra 6.
  {family: "CaptionSerif", file: "fonts/LiberationSerif-Regular.ttf", weight: "400", style: "normal"},
];

let fontsPromise: Promise<void> | null = null;

const loadFonts = () => {
  if (fontsPromise) return fontsPromise;
  fontsPromise = Promise.all(
    FACES.map(async (face) => {
      const url = staticFile(face.file);
      const font = new FontFace(face.family, `url(${url})`, {
        weight: face.weight,
        style: face.style,
      });
      const loaded = await font.load();
      (document.fonts as unknown as {add: (f: FontFace) => void}).add(loaded);
    }),
  ).then(() => undefined);
  return fontsPromise;
};

export const Fonts: React.FC = () => {
  const [handle] = useState(() => delayRender("Carregando fontes do projeto"));

  useEffect(() => {
    loadFonts()
      .then(() => continueRender(handle))
      .catch(() => continueRender(handle));
  }, [handle]);

  return null;
};
