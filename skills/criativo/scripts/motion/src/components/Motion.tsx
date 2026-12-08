import React from "react";
import {AbsoluteFill, Easing, interpolate, useCurrentFrame} from "remotion";
import {C, FONT, SAFE} from "../theme";

export const ease = Easing.bezier(0.16, 1, 0.3, 1);
export const easeDraw = Easing.bezier(0.4, 0, 0.2, 1);

/**
 * Cada peça do desenho entra em 0,2–0,4 s (6 a 12 quadros) — regra 3.
 */
export const enter = (frame: number, start: number, duration = 8, distance = 6) => {
  const p = interpolate(frame, [start, start + duration], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: ease,
  });
  return {
    opacity: p,
    translate: `0px ${(1 - p) * distance}px`,
  };
};

export const draw = (frame: number, start: number, duration = 10) =>
  interpolate(frame, [start, start + duration], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: easeDraw,
  });

/** Traço verde sob a palavra-chave — tradução do "riscado" deles na virada. */
export const Mark: React.FC<{
  children: React.ReactNode;
  delay?: number;
  color?: string;
  thickness?: number;
}> = ({children, delay = 16, color = C.green, thickness = 4}) => {
  const frame = useCurrentFrame();
  const p = draw(frame, delay, 10);
  return (
    <span style={{position: "relative", display: "inline-block", whiteSpace: "nowrap"}}>
      {children}
      <span
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          bottom: -6,
          height: thickness,
          background: color,
          transformOrigin: "left center",
          scale: `${p} 1`,
          borderRadius: 2,
        }}
      />
    </span>
  );
};

/**
 * Headline do topo: sans bold, branca, CENTRALIZADA, começando entre 17% e 20%
 * da altura (medido: 17,4%). Mesmo lugar em todos os blocos — na troca ela
 * dissolve no lugar em vez de pular (regras 1 e 4).
 */
export const Headline: React.FC<{
  children: React.ReactNode;
  top?: number;
  size?: number;
  delay?: number;
  maxWidth?: number;
  opacity?: number;
  color?: string;
}> = ({
  children,
  top = SAFE.headlineTop,
  size = 56,
  delay = 0,
  maxWidth = SAFE.headlineMax,
  opacity = 1,
  color = C.white,
}) => {
  const frame = useCurrentFrame();
  const a = enter(frame, delay, 8, 6);
  return (
    <div
      style={{
        position: "absolute",
        top,
        left: (1080 - maxWidth) / 2,
        width: maxWidth,
        fontFamily: FONT.display,
        fontWeight: 700,
        fontSize: size,
        lineHeight: 1.16,
        letterSpacing: "-0.02em",
        color,
        textAlign: "center",
        textWrap: "balance",
        opacity: a.opacity * opacity,
        translate: a.translate,
      }}
    >
      {children}
    </div>
  );
};

/** Rótulo branco, bold, médio — o texto que mora no corpo do gráfico (regra 1). */
export const Label: React.FC<{
  children: React.ReactNode;
  size?: number;
  color?: string;
  style?: React.CSSProperties;
}> = ({children, size = 32, color = C.white, style}) => (
  <div
    style={{
      fontFamily: FONT.display,
      fontSize: size,
      fontWeight: 600,
      letterSpacing: "-0.01em",
      color,
      lineHeight: 1.2,
      ...style,
    }}
  >
    {children}
  </div>
);

/** Micro-rótulo cinza, pequeno — contexto e eixos (regra 1). */
export const Micro: React.FC<{
  children: React.ReactNode;
  size?: number;
  color?: string;
  opacity?: number;
  style?: React.CSSProperties;
}> = ({children, size = 23, color = C.gray, opacity = 1, style}) => (
  <div
    style={{
      fontFamily: FONT.mono,
      fontSize: size,
      fontWeight: 500,
      letterSpacing: "0.01em",
      color,
      lineHeight: 1.3,
      opacity,
      ...style,
    }}
  >
    {children}
  </div>
);

/** Moldura da cena: fundo #050505 chapado. */
export const Scene: React.FC<{children?: React.ReactNode}> = ({children}) => (
  <AbsoluteFill style={{backgroundColor: C.bg}}>{children}</AbsoluteFill>
);
