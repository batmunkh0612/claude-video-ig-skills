import {Easing} from 'remotion';
import {loadFont as loadOswald} from '@remotion/google-fonts/Oswald';
import {loadFont as loadUnbounded} from '@remotion/google-fonts/Unbounded';
import {loadFont as loadManrope} from '@remotion/google-fonts/Manrope';

// every face carries basic Cyrillic plus Ө and Ү (cyrillic-ext) and the ₮ sign (latin-ext)
const SUBSETS: ('latin' | 'latin-ext' | 'cyrillic' | 'cyrillic-ext')[] = ['latin', 'latin-ext', 'cyrillic', 'cyrillic-ext'];
export const {fontFamily: HEAD} = loadOswald('normal', {weights: ['500', '600', '700'], subsets: SUBSETS});
export const {fontFamily: DISPLAY} = loadUnbounded('normal', {weights: ['700', '800', '900'], subsets: SUBSETS});
export const {fontFamily: SANS} = loadManrope('normal', {weights: ['500', '600', '700', '800'], subsets: SUBSETS});

export const C = {
  bg: '#06080e',
  ink: '#f4f6fb',
  live: '#ff3344',
};

// the story's beat decides its colour; anything unknown falls back to world
export const CATEGORIES: Record<string, {color: string}> = {
  world: {color: '#ff4d4d'},
  politics: {color: '#ff7a45'},
  tech: {color: '#22d3ee'},
  ai: {color: '#a78bfa'},
  science: {color: '#60a5fa'},
  sports: {color: '#a3e635'},
  entertainment: {color: '#f472b6'},
  viral: {color: '#facc15'},
  business: {color: '#34d399'},
  mongolia: {color: '#3b82f6'},
  weather: {color: '#38bdf8'},
  cyber: {color: '#22d3ee'},
  crypto: {color: '#f59e0b'},
  incident: {color: '#94a3b8'},
};
export const category = (key: string) => CATEGORIES[key] ?? CATEGORIES.world;

export const EASE = {
  out: Easing.bezier(0.22, 1, 0.36, 1),
  smooth: Easing.bezier(0.65, 0, 0.35, 1),
  snappy: Easing.bezier(0.16, 1, 0.3, 1),
  back: Easing.bezier(0.34, 1.56, 0.64, 1),
  inQuad: Easing.bezier(0.55, 0.085, 0.68, 0.53),
  linear: (t: number) => t,
};

export const clamp01 = (t: number) => Math.min(1, Math.max(0, t));
export const ramp = (f: number, start: number, dur: number, ease: (t: number) => number = EASE.linear) => ease(clamp01((f - start) / Math.max(1, dur)));
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;
export const alpha = (hex: string, a: number) => {
  const n = parseInt(hex.slice(1), 16);
  return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a.toFixed(3)})`;
};
// deterministic pseudo-random in [0, 1)
export const rand = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};
