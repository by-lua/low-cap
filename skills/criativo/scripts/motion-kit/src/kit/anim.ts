import {Easing, interpolate} from "remotion";
export const ease = Easing.bezier(0.16, 1, 0.3, 1);
export const easeDraw = Easing.bezier(0.4, 0, 0.2, 1);
/** Entrada: opacidade + subida curta. start/dur em quadros. */
export const enter = (frame: number, start: number, dur = 10, dist = 14) => {
  const p = interpolate(frame, [start, start + dur], [0, 1], {extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease});
  return {p, opacity: p, translate: `0px ${(1 - p) * dist}px`};
};
/** Progresso 0→1 (para traçar linhas, crescer barras, contar números). */
export const prog = (frame: number, start: number, dur = 14) =>
  interpolate(frame, [start, start + dur], [0, 1], {extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: easeDraw});
/** Pulso suave (0..1) para brilho. */
export const pulse = (frame: number, period = 48) => 0.5 + 0.5 * Math.sin((frame / period) * Math.PI * 2);
