import React from "react";
export const W = 1080;
export const H = 1920;
export const FPS = 30;
/** Quadros de sobreposição entre cenas = crossfade de 0,3 s. */
export const XFADE = 9;

export type Tema = {accent: string; accentSoft: string};
/** Acento DA OFERTA (a oferta escolhe; nunca o verde de outra marca). Padrão: dourado. */
export const DEFAULT_TEMA: Tema = {accent: "#E8C26A", accentSoft: "#F6E3A8"};
export const TemaCtx = React.createContext<Tema>(DEFAULT_TEMA);
export const useTema = () => React.useContext(TemaCtx);

export const C = {white: "#FFFFFF", gray: "#8A8A8A", dim: "rgba(255,255,255,0.42)", bg: "#050505"};
export const FONT = {display: "'Space Grotesk', sans-serif", ui: "'Inter', sans-serif", serif: "'CaptionSerif', serif"};
/** Geometria do formato (headline a 17%, legenda a 75,7%, nada abaixo de 78%). */
export const SAFE = {x: 140, headlineTop: 322, headlineMax: 900, captionTop: 1430, floor: 1498, contentTop: 520, contentBottom: 1380};
