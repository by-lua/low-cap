import React from "react";
/** Ícones de linha (grade 24×24, traço 1,6). Itens: string = path; {c:[cx,cy,r]} = círculo. Acrescentar o do tema da oferta aqui. */
type El = string | {c: [number, number, number]};
export const ICONS: Record<string, El[]> = {
  book: ["M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z", "M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"],
  crown: ["M2 4l3 12h14l3-12-6 4-4-6-4 6-6-4z", "M5 20h14"],
  heart: ["M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21.2l7.8-7.7 1-1.1a5.5 5.5 0 0 0 0-7.8z"],
  sun: [{c: [12, 12, 4]}, "M12 2v2", "M12 20v2", "M4.9 4.9l1.4 1.4", "M17.7 17.7l1.4 1.4", "M2 12h2", "M20 12h2", "M4.9 19.1l1.4-1.4", "M17.7 6.3l1.4-1.4"],
  cross: ["M12 3v18", "M7 8h10"],
  zap: ["M13 2L3 14h9l-1 8 10-12h-9l1-8z"],
  tree: ["M12 3v18", "M12 8l-5 4", "M12 8l5 4", "M7 12v5", "M17 12v5", {c: [12, 3, 1.5]} as unknown as string],
  person: ["M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2", {c: [12, 7, 4]}],
  check: ["M20 6L9 17l-5-5"],
  calendar: ["M3 5h18v16H3z", "M3 10h18", "M8 3v4", "M16 3v4"],
  moon: ["M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"],
  star: ["M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8-6.2-3.3-6.2 3.3 1.2-6.8-5-4.9 6.9-1z"],
  eye: ["M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z", {c: [12, 12, 3]}],
  map: ["M9 3L3 5v16l6-2 6 2 6-2V3l-6 2-6-2z", "M9 3v16", "M15 5v16"],
  file: ["M14 2H6a2 2 0 0 0-2 2v16h16V8z", "M14 2v6h6", "M8 13h8", "M8 17h6"],
  clock: [{c: [12, 12, 9]}, "M12 7v5l3 2"],
  target: [{c: [12, 12, 9]}, {c: [12, 12, 5]}, {c: [12, 12, 1.2]}],
  scroll: ["M8 3h11v15a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3v-1h11v1a1 1 0 0 0 2 0V3", "M8 3a3 3 0 0 0-3 3v11", "M11 8h5", "M11 12h5"],
  dove: ["M3 14c3-1 5-3 6-6 1 2 3 3 5 3-1-3 0-6 3-7 0 3 2 4 4 5-1 5-5 9-11 9-3 0-5-1-7-4z"],
};
export const Icon: React.FC<{name: string; size: number; color: string; stroke?: number}> = ({name, size, color, stroke = 1.6}) => {
  const els = ICONS[name] ?? ICONS.star;
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth={stroke} strokeLinecap="round" strokeLinejoin="round">
      {els.map((e, i) => (typeof e === "string" ? <path key={i} d={e} /> : <circle key={i} cx={e.c[0]} cy={e.c[1]} r={e.c[2]} />))}
    </svg>
  );
};
