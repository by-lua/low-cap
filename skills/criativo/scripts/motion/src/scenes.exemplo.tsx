import React from "react";
import {interpolate, interpolateColors, useCurrentFrame} from "remotion";
import {C, FONT, SAFE} from "./theme";
import {Headline, Label, Mark, Micro, Scene, draw, enter} from "./components/Motion";
import {HatchDefs, curveAreaPath, curvePath, curveValue, hourToX} from "./components/chart";

const RED = "#FF4D4D"; // só para a palavra "vermelho" (pedido da Lua)
const X0 = 140;
const <projeto-isolado> = 940;
const W = <projeto-isolado> - X0;

const clamp = {extrapolateLeft: "clamp", extrapolateRight: "clamp"} as const;

/** Linha/curva desenhada da esquerda para a direita (pathLength = 1). */
const Stroke: React.FC<{d: string; p: number; color?: string; width?: number; dash?: string}> = ({
  d,
  p,
  color = C.white,
  width = 3,
  dash,
}) => (
  <path
    d={d}
    pathLength={1}
    fill="none"
    stroke={color}
    strokeWidth={width}
    strokeLinecap="round"
    strokeLinejoin="round"
    strokeDasharray={dash ?? 1}
    strokeDashoffset={dash ? 0 : 1 - p}
    opacity={dash ? p : 1}
  />
);

const Axis: React.FC<{baseY: number; at: number}> = ({baseY, at}) => {
  const frame = useCurrentFrame();
  const p = draw(frame, at, 10);
  const a = enter(frame, at + 6, 6, 3);
  return (
    <>
      <line <projeto-isolado>={X0} x2={X0 + W * p} y1={baseY} y2={baseY} stroke={C.white} strokeWidth={2} />
      {[0, 6, 12, 18, 24].map((h) => (
        <foreignObject key={h} x={hourToX(h, X0, <projeto-isolado>) - 40} y={baseY + 14} width={80} height={40}>
          <div style={{opacity: a.opacity, textAlign: "center"}}>
            <Micro size={22}>{h}h</Micro>
          </div>
        </foreignObject>
      ))}
    </>
  );
};

const Chart: React.FC<{children: React.ReactNode; top: number; height: number}> = ({children, top, height}) => (
  <svg width={1080} height={height} style={{position: "absolute", left: 0, top}} viewBox={`0 0 1080 ${height}`}>
    {children}
  </svg>
);

/* ------------------------------------------------------------------ M1 */
export const M1: React.FC = () => {
  const f = useCurrentFrame();
  const clock = enter(f, 4, 8, 6);
  const panel = enter(f, 14, 8, 8);
  const fill = interpolate(f, [26, 62], [0, 0.7], {...clamp, easing: (t) => 1 - Math.pow(1 - t, 3)});
  const pct = Math.round(fill * 100);
  const micro = enter(f, 64, 6, 2);
  const BAR_W = 800;
  return (
    <Scene>
      <Headline delay={0}>
        Você acorda no <span style={{color: RED}}>vermelho</span>.
      </Headline>
      <div
        style={{
          position: "absolute",
          top: 600,
          width: 1080,
          textAlign: "center",
          fontFamily: FONT.mono,
          fontWeight: 600,
          fontSize: 168,
          letterSpacing: "-0.04em",
          color: C.white,
          opacity: clock.opacity,
          translate: clock.translate,
        }}
      >
        03:00
      </div>
      <div style={{position: "absolute", left: X0, top: 880, width: W, opacity: panel.opacity, translate: panel.translate}}>
        <div style={{display: "flex", justifyContent: "space-between", alignItems: "baseline"}}>
          <Label size={32}>Gasto do dia</Label>
          <div style={{fontFamily: FONT.mono, fontWeight: 600, fontSize: 52, color: C.white}}>{pct}%</div>
        </div>
        <svg width={BAR_W} height={52} style={{marginTop: 10, display: "block"}}>
          <HatchDefs id="h1" lineOpacity={0.8} spacing={9} />
          <rect x={1} y={1} width={BAR_W - 2} height={50} rx={8} fill="none" stroke={C.white} strokeWidth={2} />
          <rect x={1} y={1} width={Math.max(0, (BAR_W - 2) * fill)} height={50} rx={8} fill="url(#h1)" />
        </svg>
        <div style={{display: "flex", justifyContent: "space-between", alignItems: "baseline", marginTop: 44}}>
          <Label size={32}>Vendas</Label>
          <div style={{fontFamily: FONT.mono, fontWeight: 600, fontSize: 52, color: C.gray}}>0</div>
        </div>
        <svg width={BAR_W} height={52} style={{marginTop: 10, display: "block"}}>
          <rect x={1} y={1} width={BAR_W - 2} height={50} rx={8} fill="none" stroke={C.gray} strokeWidth={2} />
        </svg>
      </div>
      <div style={{position: "absolute", left: 0, width: 1080, top: 1235, textAlign: "center", opacity: micro.opacity}}>
        <Micro>exemplo ilustrativo</Micro>
      </div>
    </Scene>
  );
};

/* ------------------------------------------------------------------ M2 */
export const M2: React.FC = () => {
  const f = useCurrentFrame();
  const baseY = 1010;
  const amp = 380;
  const o = {peak: 20, sigmaLeft: 3.0, sigmaRight: 2.0, amp, x0: X0, <projeto-isolado>: <projeto-isolado>, baseY};
  const lineY = baseY - 250;
  const pc = draw(f, 30, 36);
  const pl = draw(f, 70, 14);
  const pa = draw(f, 92, 12);
  const label = enter(f, 100, 8, 4);
  const dot = enter(f, 66, 6, 0);
  const note = enter(f, 150, 8, 4);
  return (
    <Scene>
      <Headline>
        Não é o criativo.
        <br />É o relógio.
      </Headline>
      <Chart top={520} height={820}>
        <g transform="translate(0,-520)">
          <HatchDefs id="h2" lineOpacity={0.7} spacing={9} />
          <Axis baseY={baseY} at={10} />
          <Stroke d={curvePath(o)} p={pc} width={4} />
          <g opacity={dot.opacity}>
            <circle cx={hourToX(20, X0, <projeto-isolado>)} cy={baseY - amp} r={11} fill={C.white} />
          </g>
          <Stroke d={`M${X0},${lineY} L${<projeto-isolado>},${lineY}`} p={pl} color={C.gray} width={2} dash="10 10" />
          <path d={curveAreaPath({...o, lineY, hourEnd: 7})} fill="url(#h2)" opacity={pa} />
        </g>
      </Chart>
      <div style={{position: "absolute", left: X0, top: 700, opacity: label.opacity, translate: label.translate}}>
        <Micro color={C.white} size={24}>verba sem comprador</Micro>
      </div>
      <div style={{position: "absolute", left: X0, width: W, top: 1090, opacity: note.opacity, translate: note.translate}}>
        <Micro size={24}>o pico é o do histórico da SUA oferta</Micro>
      </div>
    </Scene>
  );
};

/* ------------------------------------------------------------------ M3 */
const STEPS = [
  {n: "1", t: "Madrugada", s: "mínimo dentro da janela"},
  {n: "2", t: "Base de volta", s: "orçamento normal ao sair da janela"},
  {n: "3", t: "Distribuição do dia", s: "libera conforme a curva"},
];
export const M3: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Scene>
      <Headline>
        Dar <Mark delay={14}>horário</Mark> pra verba.
      </Headline>
      {STEPS.map((s, i) => {
        const a = enter(f, 22 + i * 12, 9, 8);
        return (
          <div
            key={s.n}
            style={{
              position: "absolute",
              left: X0,
              width: W,
              top: 620 + i * 190,
              display: "flex",
              alignItems: "center",
              gap: 34,
              opacity: a.opacity,
              translate: a.translate,
            }}
          >
            <div
              style={{
                width: 96,
                height: 96,
                borderRadius: 999,
                border: `2px solid ${C.green}`,
                color: C.green,
                fontFamily: FONT.mono,
                fontWeight: 600,
                fontSize: 44,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
              }}
            >
              {s.n}
            </div>
            <div>
              <Label size={44}>{s.t}</Label>
              <Micro size={24}>{s.s}</Micro>
            </div>
          </div>
        );
      })}
    </Scene>
  );
};

/* ------------------------------------------------------------------ M4 */
const Toggle: React.FC<{on: number}> = ({on}) => (
  <div style={{width: 84, height: 44, borderRadius: 999, border: `2px solid ${C.green}`, position: "relative"}}>
    <div
      style={{
        position: "absolute",
        top: 4,
        left: 4 + 40 * on,
        width: 32,
        height: 32,
        borderRadius: 999,
        background: interpolateColors(on, [0, 1], [C.gray, C.green]),
      }}
    />
  </div>
);
export const M4: React.FC = () => {
  const f = useCurrentFrame();
  const card = enter(f, 8, 9, 8);
  const r1 = enter(f, 20, 8, 4);
  const r2 = enter(f, 30, 8, 4);
  const on = draw(f, 44, 8);
  const bar = enter(f, 58, 8, 6);
  const seg = draw(f, 66, 14);
  const lab = enter(f, 80, 8, 4);
  const row: React.CSSProperties = {display: "flex", justifyContent: "space-between", alignItems: "center"};
  return (
    <Scene>
      <Headline>
        <span style={{color: C.green}}>1</span> · Regra Madrugada
      </Headline>
      <div
        style={{
          position: "absolute",
          left: X0,
          top: 560,
          width: W,
          padding: "34px 40px",
          borderRadius: 24,
          border: `2px solid ${C.white}`,
          display: "flex",
          flexDirection: "column",
          gap: 30,
          opacity: card.opacity,
          translate: card.translate,
        }}
      >
        <Micro size={24}>Regras › + Madrugada</Micro>
        <div style={{...row, opacity: r1.opacity, translate: r1.translate}}>
          <Label size={34}>Janela</Label>
          <div style={{fontFamily: FONT.mono, fontWeight: 600, fontSize: 40, color: C.white}}>00h → 06h</div>
        </div>
        <div style={{...row, opacity: r2.opacity, translate: r2.translate}}>
          <Label size={34}>Orçamento</Label>
          <div style={{fontFamily: FONT.mono, fontWeight: 600, fontSize: 32, color: C.white}}>mínimo do Meta</div>
        </div>
        <div style={row}>
          <Label size={34}>Regra</Label>
          <Toggle on={on} />
        </div>
      </div>
      <div style={{position: "absolute", left: X0, top: 1100, width: W, opacity: bar.opacity, translate: bar.translate}}>
        <svg width={W} height={70}>
          <HatchDefs id="h4" lineOpacity={0.8} spacing={9} />
          <rect x={1} y={1} width={W - 2} height={68} rx={8} fill="none" stroke={C.white} strokeWidth={2} />
          <rect x={1} y={1} width={(W / 4) * seg} height={68} rx={8} fill="url(#h4)" />
          <line <projeto-isolado>={W / 4} x2={W / 4} y1={1} y2={69} stroke={C.white} strokeWidth={2} opacity={seg} />
        </svg>
        <div style={{display: "flex", marginTop: 14, opacity: lab.opacity}}>
          <div style={{width: W / 4, textAlign: "center"}}>
            <Micro color={C.white} size={24}>mínimo</Micro>
          </div>
          <div style={{width: (W * 3) / 4, textAlign: "center"}}>
            <Micro size={24}>base normal</Micro>
          </div>
        </div>
      </div>
    </Scene>
  );
};

/* ------------------------------------------------------------------ M5 */
export const M5: React.FC = () => {
  const f = useCurrentFrame();
  const baseY = 1050;
  const lowY = baseY - 70;
  const highY = baseY - 330;
  const xc = hourToX(6, X0, <projeto-isolado>);
  const p1 = draw(f, 18, 14);
  const p2 = draw(f, 40, 16);
  const mk = enter(f, 36, 8, 4);
  const labLow = enter(f, 30, 8, 4);
  const labHigh = enter(f, 60, 8, 4);
  const d1 = `M${X0},${lowY} L${xc},${lowY}`;
  const d2 = `M${xc},${lowY} L${xc},${highY} L${<projeto-isolado>},${highY}`;
  return (
    <Scene>
      <Headline>
        <span style={{color: C.green}}>2</span> · Devolve o orçamento normal
      </Headline>
      <Chart top={520} height={820}>
        <g transform="translate(0,-520)">
          <HatchDefs id="h5" lineOpacity={0.8} spacing={9} />
          <Axis baseY={baseY} at={6} />
          <rect x={X0} y={lowY} width={(xc - X0) * p1} height={baseY - lowY} fill="url(#h5)" />
          <Stroke d={d1} p={p1} width={4} />
          <Stroke d={d2} p={p2} width={4} />
          <g opacity={mk.opacity}>
            <line <projeto-isolado>={xc} x2={xc} y1={highY - 40} y2={baseY} stroke={C.gray} strokeWidth={2} strokeDasharray="8 8" />
            <circle cx={xc} cy={lowY} r={10} fill={C.white} />
          </g>
        </g>
      </Chart>
      <div style={{position: "absolute", left: X0, top: 1130, opacity: labLow.opacity, translate: labLow.translate}}>
        <Micro size={24}>mínimo na janela</Micro>
      </div>
      <div style={{position: "absolute", left: xc + 20, top: 640, opacity: labHigh.opacity, translate: labHigh.translate}}>
        <Label size={34}>orçamento normal</Label>
        <Micro size={24}>a partir das 06h</Micro>
      </div>
    </Scene>
  );
};

/* ------------------------------------------------------------------ M6 */
export const M6: React.FC = () => {
  const f = useCurrentFrame();
  const baseY = 1060;
  const amp = 360;
  const o = {peak: 20, sigmaLeft: 3.0, sigmaRight: 2.0, amp, x0: X0, <projeto-isolado>: <projeto-isolado>, baseY};
  const top = baseY - 440;
  // teto acumulado por faixa (% do orçamento liberado até o fim da faixa)
  const bands = [
    {from: 0, to: 6, pct: 0.08},
    {from: 6, to: 12, pct: 0.3},
    {from: 12, to: 18, pct: 0.6},
    {from: 18, to: 24, pct: 1},
  ];
  const pc = draw(f, 14, 24);
  const stair = (upTo: number) => {
    let d = "";
    bands.forEach((b, i) => {
      const y = baseY - b.pct * 440;
      const x0 = hourToX(b.from, X0, <projeto-isolado>);
      const <projeto-isolado> = hourToX(b.to, X0, <projeto-isolado>);
      d += i === 0 ? `M${x0},${baseY - 0} L${x0},${y}` : ` L${x0},${y}`;
      d += ` L${<projeto-isolado>},${y}`;
    });
    return d;
  };
  const ps = draw(f, 44, 40);
  const dot = enter(f, 88, 6, 0);
  const lab = enter(f, 92, 8, 4);
  const lab2 = enter(f, 52, 8, 4);
  return (
    <Scene>
      <Headline size={52}>
        <span style={{color: C.green}}>3</span> · Distribuição da verba no dia
      </Headline>
      <Chart top={560} height={760}>
        <g transform="translate(0,-560)">
          <Axis baseY={baseY} at={6} />
          <Stroke d={curvePath(o)} p={pc} color={C.gray} width={3} />
          <Stroke d={stair(24)} p={ps} width={4} />
          <g opacity={dot.opacity}>
            <circle cx={hourToX(20, X0, <projeto-isolado>)} cy={baseY - amp} r={11} fill={C.white} />
          </g>
        </g>
      </Chart>
      <div style={{position: "absolute", left: X0, top: 640, opacity: lab2.opacity, translate: lab2.translate}}>
        <Micro color={C.white} size={24}>verba liberada no dia</Micro>
      </div>
      <div style={{position: "absolute", left: X0, top: 1160, width: W, textAlign: "right", opacity: lab.opacity, translate: lab.translate}}>
        <Micro size={24}>curva de vendas da oferta</Micro>
      </div>
    </Scene>
  );
};

/* ------------------------------------------------------------------ M7 */
export const M7: React.FC = () => {
  const f = useCurrentFrame();
  const card = enter(f, 6, 9, 8);
  const pill = enter(f, 16, 8, 4);
  const budget = interpolate(f, [26, 48], [1, 0.16], {...clamp, easing: (t) => 1 - Math.pow(1 - t, 3)});
  const lab = enter(f, 50, 8, 4);
  const BW = 640;
  return (
    <Scene>
      <Headline>
        A campanha segue <Mark delay={14}>ligada</Mark>.
      </Headline>
      <div
        style={{
          position: "absolute",
          left: X0,
          top: 600,
          width: W,
          padding: "40px 48px",
          borderRadius: 24,
          border: `2px solid ${C.white}`,
          display: "flex",
          flexDirection: "column",
          gap: 34,
          opacity: card.opacity,
          translate: card.translate,
        }}
      >
        <div style={{display: "flex", justifyContent: "space-between", alignItems: "center"}}>
          <Label size={38}>Campanha</Label>
          <div
            style={{
              padding: "8px 26px",
              borderRadius: 999,
              border: `2px solid ${C.green}`,
              color: C.green,
              fontFamily: FONT.mono,
              fontWeight: 600,
              fontSize: 26,
              opacity: pill.opacity,
            }}
          >
            ATIVA
          </div>
        </div>
        <div>
          <Micro size={24}>Orçamento</Micro>
          <svg width={BW} height={40} style={{display: "block", marginTop: 12}}>
            <HatchDefs id="h7" lineOpacity={0.8} spacing={9} />
            <rect x={1} y={1} width={BW - 2} height={38} rx={8} fill="none" stroke={C.white} strokeWidth={2} />
            <rect x={1} y={1} width={(BW - 2) * budget} height={38} rx={8} fill="url(#h7)" />
          </svg>
        </div>
      </div>
      <div style={{position: "absolute", left: X0, width: W, top: 1000, textAlign: "center", opacity: lab.opacity, translate: lab.translate}}>
        <Label size={36} color={C.gray}>
          muda o orçamento, não a campanha
        </Label>
      </div>
    </Scene>
  );
};

/* ------------------------------------------------------------------ M8 */
export const M8: React.FC = () => {
  const f = useCurrentFrame();
  const line1 = enter(f, 4, 8, 4);
  const baseY = 1160;
  const o = {peak: 20, sigmaLeft: 3.0, sigmaRight: 2.0, amp: 200, x0: X0, <projeto-isolado>: <projeto-isolado>, baseY};
  const pFlat = draw(f, 12, 14);
  const pCurve = draw(f, 74, 22);
  const lab1 = enter(f, 24, 8, 4);
  const lab2 = enter(f, 100, 8, 4);
  const flatY = baseY - 120;
  return (
    <Scene>
      <div
        style={{
          position: "absolute",
          top: SAFE.headlineTop,
          left: 0,
          width: 1080,
          textAlign: "center",
          fontFamily: FONT.display,
          fontWeight: 600,
          fontSize: 44,
          color: C.gray,
          opacity: line1.opacity,
          translate: line1.translate,
        }}
      >
        Gasto fixo é torcida.
      </div>
      <Headline top={410} delay={56}>
        Gasto por horário é <Mark delay={70}>controle</Mark>.
      </Headline>
      <Chart top={600} height={640}>
        <g transform="translate(0,-600)">
          <line <projeto-isolado>={X0} x2={<projeto-isolado>} y1={baseY} y2={baseY} stroke={C.white} strokeWidth={2} />
          <Stroke d={`M${X0},${flatY} L${<projeto-isolado>},${flatY}`} p={pFlat} color={C.gray} width={3} />
          <Stroke d={curvePath(o)} p={pCurve} width={4} />
        </g>
      </Chart>
      <div style={{position: "absolute", left: X0, top: 1090 - 90, opacity: lab1.opacity}}>
        <Micro size={24}>fixo</Micro>
      </div>
      <div style={{position: "absolute", left: 560, top: 870, opacity: lab2.opacity}}>
        <Micro color={C.white} size={24}>por horário</Micro>
      </div>
    </Scene>
  );
};

/* ------------------------------------------------------------------ M9 */
export const M9: React.FC = () => {
  const f = useCurrentFrame();
  const line1 = enter(f, 4, 6, 4);
  const card = enter(f, 3, 8, 8);
  const icon = enter(f, 6, 6, 2);
  const name = enter(f, 14, 6, 2);
  const underline = draw(f, 22, 8);
  const pill = enter(f, 34, 6, 2);
  const fill = interpolate(f, [52, 62], [0, 1], clamp);
  const pillText = interpolateColors(f, [56, 64], [C.green, C.ink]);
  const following = f >= 58;
  return (
    <Scene>
      <div
        style={{
          position: "absolute",
          top: SAFE.headlineTop,
          left: 0,
          width: 1080,
          textAlign: "center",
          fontFamily: FONT.display,
          fontWeight: 600,
          fontSize: 40,
          color: C.gray,
          opacity: line1.opacity,
          translate: line1.translate,
        }}
      >
        Uma regra do Sua Marca por vez.
      </div>
      <Headline delay={8} size={56} top={388}>
        Segue pra ver a <Mark delay={18}>próxima</Mark>
      </Headline>
      <div
        style={{
          position: "absolute",
          left: 110,
          top: 720,
          width: 860,
          height: 440,
          borderRadius: 30,
          border: `1.5px solid ${C.greenDark}`,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          gap: 22,
          opacity: card.opacity,
          translate: card.translate,
        }}
      >
        <div
          style={{
            width: 96,
            height: 96,
            borderRadius: 26,
            border: `3px solid ${C.white}`,
            position: "relative",
            opacity: icon.opacity,
            translate: icon.translate,
          }}
        >
          <div style={{position: "absolute", inset: 22, borderRadius: 999, border: `3px solid ${C.white}`}} />
          <div style={{position: "absolute", top: 14, right: 14, width: 9, height: 9, borderRadius: 999, background: C.white}} />
        </div>
        <div
          style={{
            fontFamily: FONT.display,
            fontWeight: 700,
            fontSize: 68,
            letterSpacing: "-0.03em",
            color: C.white,
            lineHeight: 1,
            opacity: name.opacity,
            translate: name.translate,
          }}
        >
          @sua-marca
        </div>
        <div style={{width: 380, height: 3, background: C.green, borderRadius: 2, transformOrigin: "left center", scale: `${underline} 1`}} />
        <div
          style={{
            position: "relative",
            marginTop: 8,
            padding: "14px 44px",
            borderRadius: 999,
            border: `1.5px solid ${C.green}`,
            overflow: "hidden",
            opacity: pill.opacity,
            translate: pill.translate,
          }}
        >
          <div style={{position: "absolute", inset: 0, background: C.green, transformOrigin: "left center", scale: `${fill} 1`}} />
          <div style={{position: "relative", fontFamily: FONT.display, fontWeight: 700, fontSize: 32, color: pillText}}>
            {following ? "Seguindo" : "Seguir"}
          </div>
        </div>
      </div>
    </Scene>
  );
};

export const SCENE_COMPONENTS: Record<string, React.FC> = {m1: M1, m2: M2, m3: M3, m4: M4, m5: M5, m6: M6, m7: M7, m8: M8, m9: M9};
