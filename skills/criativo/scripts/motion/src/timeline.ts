import type {Cue} from "./components/Caption";

export const FPS = 30;
/** Quadros de sobreposição entre cenas = crossfade de 0,3 s (regra 4 do estilo). */
export const XFADE = 9;

export type SceneDef = {
  id: string;
  /** duração da cena em segundos (a narração + respiro). Trocar pelo medido do áudio. */
  dur: number;
  /** narração da cena, palavra por palavra (vira a legenda). */
  words: string[];
  /** onde a fala começa dentro da cena, em segundos */
  speechAt: number;
  /** duração da fala em segundos (estimada: palavras ÷ 2,6; trocar pelo medido) */
  speechDur: number;
  /** legenda já calculada (quando vem do áudio real); sem isto, espalha as palavras. */
  cues?: Cue[];
  /** palavras com tempo real (segundos a partir do início da cena) */
  timed?: {w: string; from: number; to: number}[];
  /** a cena tem narração em audio/<voz>/<id>.mp3 */
  voiced?: boolean;
};

const est = (n: number) => +(n / 2.6).toFixed(2);
const w = (s: string) => s.split(/\s+/);

const L1 = w("Três da manhã. Setenta por cento do orçamento do dia já foi embora, e nenhuma venda.");
const L2 = w("Não é o criativo. É o relógio. Olha o seu histórico: se a oferta quase não vende de madrugada, a verba não precisa estar lá.");
const L3 = w("A solução é dar horário pra verba. Em três passos.");
const L4 = w("Um. Regra Madrugada: você escolhe a janela e o orçamento cai pro mínimo que o Meta aceita.");
const L5 = w("Dois. Na hora que você definiu, ela devolve o orçamento normal.");
const L6 = w("Três. Distribuição da verba no dia: o gasto só vai sendo liberado conforme a curva de vendas da oferta.");
const L7 = w("E a campanha segue ligada. Muda o orçamento, não a campanha.");
const L8 = w("Gasto fixo é torcida. Gasto por horário é controle.");

export const SCENES: SceneDef[] = [
  {id: "m1", words: L1, speechAt: 0.4, speechDur: est(L1.length), dur: 7.4},
  {id: "m2", words: L2, speechAt: 0.4, speechDur: est(L2.length), dur: 10.4},
  {id: "m3", words: L3, speechAt: 0.3, speechDur: est(L3.length), dur: 4.6},
  {id: "m4", words: L4, speechAt: 0.3, speechDur: est(L4.length), dur: 7.6},
  {id: "m5", words: L5, speechAt: 0.3, speechDur: est(L5.length), dur: 5.2},
  {id: "m6", words: L6, speechAt: 0.3, speechDur: est(L6.length), dur: 8.6},
  {id: "m7", words: L7, speechAt: 0.3, speechDur: est(L7.length), dur: 4.8},
  {id: "m8", words: L8, speechAt: 0.4, speechDur: est(L8.length), dur: 4.8},
  {id: "m9", words: [], speechAt: 0, speechDur: 0, dur: 4.2},
];

/** Legenda de uma cena: as palavras espalhadas uniformemente na janela da fala. */
export const cuesFor = (s: SceneDef): Cue[] =>
  s.cues ?? (s.words.length ? [{t: s.speechAt, d: s.speechDur, w: s.words}] : []);

/** Palavras com tempo para a legenda em frases (real, ou espalhado quando não há áudio). */
export const timedFor = (s: SceneDef) =>
  s.timed ??
  s.words.map((w, i) => {
    const slot = s.speechDur / Math.max(1, s.words.length);
    return {w, from: s.speechAt + i * slot, to: s.speechAt + (i + 1) * slot};
  });

export type VoiceWord = {w: string; from: number; to: number};
export type VoiceData = Record<string, {dur: number; words: VoiceWord[]}>;

/** Cenas com a duração e a legenda do áudio real de uma voz. */
export const scenesWithVoice = (data: VoiceData): SceneDef[] =>
  SCENES.map((s) => {
    const v = data[s.id];
    if (!v) return s;
    const at = 0.3;
    const tail = s.id === "m8" ? 1.0 : 0.7;
    const cues: Cue[] = v.words.map((w, i) => {
      const next = v.words[i + 1]?.from ?? w.to + 0.2;
      return {t: at + w.from, d: Math.max(0.2, Math.min(0.9, next - w.from)), w: [w.w]};
    });
    return {...s, speechAt: at, speechDur: v.dur, dur: +(at + v.dur + tail).toFixed(3), cues, voiced: true, timed: v.words.map((w) => ({w: w.w, from: at + w.from, to: at + w.to}))};
  });

/** início de cada cena em quadros, com a sobreposição do crossfade. */
export const starts = (scenes: SceneDef[] = SCENES): number[] => {
  const out: number[] = [];
  let acc = 0;
  for (const s of scenes) {
    out.push(acc);
    acc += Math.round(s.dur * FPS) - XFADE;
  }
  return out;
};
export const totalFrames = (scenes: SceneDef[] = SCENES): number => {
  const st = starts(scenes);
  const last = scenes[scenes.length - 1];
  return st[st.length - 1] + Math.round(last.dur * FPS);
};
export const TOTAL_FRAMES = totalFrames();
