export const W = 1080;
export const H = 1920;
export const FPS = 30;

/**
 * Paleta.
 * - Fundo: #050505 (RGB 5,5,5) — RESUMO-DO-ESTILO, regra 2 ("não #000").
 * - Dois tons semânticos: branco = o dado/a afirmação; #8A8A8A = o que está
 *   velho, errado ou é contexto (regra 7). Vermelho não existe no formato.
 * - Verde = identidade do a marca , usado só como acento
 *   de marca (número do passo, hachura de "espaço/verba", cartão do CTA).
 */
export const C = {
  bg: "#050505",
  ink: "#050505",
  white: "#FFFFFF",
  gray: "#8A8A8A",
  green: "#8DD644",
  greenDark: "#4A8A16",
  greenLight: "#C6EE9C",
};

export const FONT = {
  display: "'Space Grotesk', sans-serif",
  mono: "'JetBrains Mono', monospace",
  serif: "'CaptionSerif', serif",
};

/**
 * Geometria medida nos 4 vídeos originais (frames 512×910):
 * - headline começa a 17,4% e a mancha de texto termina a 20,3% (regra 1);
 * - legenda entre 75,1% e 76,6% (regra 1/6);
 * - nada abaixo de ~78% (área da interface do Instagram);
 * - margem lateral do conteúdo ~13%.
 */
export const SAFE = {
  x: 140, // 13% de 1080
  headlineTop: 322, // topo da caixa; cap-top medido ≈ 17,4%
  headlineMax: 900,
  captionTop: 1430, // topo da caixa de linha; centro do texto ≈ 75,7%
  floor: 1498, // 78% — nada abaixo
};
