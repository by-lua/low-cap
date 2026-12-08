import React from "react";

/**
 * Hachura diagonal — textura de ÁREA/VOLUME (regra do RESUMO: "hachura é
 * sempre volume"), não sinal de "negativo". O destaque é branco sólido.
 */
export const HatchDefs: React.FC<{
  id: string;
  color?: string;
  lineOpacity?: number;
  spacing?: number;
  strokeWidth?: number;
}> = ({id, color = "#FFFFFF", lineOpacity = 0.5, spacing = 7, strokeWidth = 1.4}) => (
  <defs>
    <pattern
      id={id}
      width={spacing}
      height={spacing}
      patternUnits="userSpaceOnUse"
      patternTransform="rotate(45)"
    >
      <line
        <projeto-isolado>="0"
        y1="0"
        x2="0"
        y2={spacing}
        stroke={color}
        strokeWidth={strokeWidth}
        strokeOpacity={lineOpacity}
      />
    </pattern>
  </defs>
);

export type CurveOpts = {
  peak: number; // hora do pico (0–24)
  sigmaLeft: number;
  sigmaRight: number;
  amp: number;
  x0: number;
  <projeto-isolado>: number;
  baseY: number;
  hours?: number; // até onde desenhar
  samples?: number;
};

export const hourToX = (h: number, x0: number, <projeto-isolado>: number) => x0 + (h / 24) * (<projeto-isolado> - x0);

export const curveValue = (h: number, peak: number, sigmaLeft: number, sigmaRight: number) => {
  const sigma = h < peak ? sigmaLeft : sigmaRight;
  return Math.exp(-((h - peak) ** 2) / (2 * sigma ** 2));
};

/** Caminho da curva (stroke draw) — desenhado da esquerda para a direita. */
export const curvePath = (o: CurveOpts) => {
  const {peak, sigmaLeft, sigmaRight, amp, x0, <projeto-isolado>, baseY, hours = 24, samples = 200} = o;
  const pts: string[] = [];
  for (let i = 0; i <= samples; i++) {
    const h = (i / samples) * hours;
    const x = hourToX(h, x0, <projeto-isolado>);
    const y = baseY - curveValue(h, peak, sigmaLeft, sigmaRight) * amp;
    pts.push(`${i === 0 ? "M" : "L"}${x.toFixed(2)},${y.toFixed(2)}`);
  }
  return pts.join(" ");
};

/** Área entre uma linha reta (verba) e a curva, no trecho 0..hourEnd. */
export const curveAreaPath = (o: CurveOpts & {lineY: number; hourEnd: number}) => {
  const {peak, sigmaLeft, sigmaRight, amp, x0, <projeto-isolado>, baseY, lineY, hourEnd, samples = 120} = o;
  const top: string[] = [`M${hourToX(0, x0, <projeto-isolado>)},${lineY}`];
  top.push(`L${hourToX(hourEnd, x0, <projeto-isolado>).toFixed(2)},${lineY}`);
  const bottom: string[] = [];
  for (let i = samples; i >= 0; i--) {
    const h = (i / samples) * hourEnd;
    const x = hourToX(h, x0, <projeto-isolado>);
    const y = baseY - curveValue(h, peak, sigmaLeft, sigmaRight) * amp;
    bottom.push(`L${x.toFixed(2)},${y.toFixed(2)}`);
  }
  return [...top, ...bottom, "Z"].join(" ");
};
