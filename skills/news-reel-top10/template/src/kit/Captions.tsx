import React from 'react';
import {C, SANS, alpha} from '../theme';
import {FPS, LINES, STORIES, VO_AT} from '../timeline';

const MAX_CHARS = 24;

// break a line's words into short chunks so the caption never runs past two lines
const chunks = (line: number) => {
  const out: {words: number[]}[] = [];
  let cur: number[] = [];
  let len = 0;
  LINES[line].words.forEach((w, i) => {
    if (cur.length && len + w.text.length > MAX_CHARS) {
      out.push({words: cur});
      cur = [];
      len = 0;
    }
    cur.push(i);
    len += w.text.length + 1;
  });
  if (cur.length) out.push({words: cur});
  return out;
};
const CHUNKS = LINES.map((_, i) => chunks(i));

// the spoken words, a chunk at a time, the word being said lit in the story colour (in white on a story about deaths)
export const Captions: React.FC<{f: number; line: number; color: string}> = ({f, line, color}) => {
  const words = LINES[line].words;
  const t = (f - VO_AT[line]) / FPS;
  if (t < -0.2 || t > LINES[line].duration + 0.3) return null;
  // a word is said until the next one starts when the gap is short: the voice says "доллар" after "$17 тэрбум"
  const endOf = (i: number) => (words[i + 1] && words[i + 1].start - words[i].end < 0.5 ? words[i + 1].start : words[i].end);
  const chunk = CHUNKS[line].find((c) => t < endOf(c.words[c.words.length - 1]) + 0.05) ?? CHUNKS[line][CHUNKS[line].length - 1];
  const somber = STORIES[line - 1]?.tone === 'somber';
  const lit = somber ? C.ink : color;
  // just above Instagram's profile row (y 1700), left of its like, comment and share column (x 920 on), and 96 px in
  // from the left, which a tall phone crops by about 47 px
  return (
    <div style={{position: 'absolute', left: 96, width: 804, bottom: 1920 - 1630, display: 'flex', justifyContent: 'center'}}>
      <div style={{
        boxSizing: 'border-box', maxWidth: '100%', padding: '14px 26px', borderRadius: 22, background: alpha(C.bg, 0.66),
        display: 'flex', flexWrap: 'wrap', justifyContent: 'center', columnGap: 13, rowGap: 2,
        fontFamily: SANS, fontWeight: 800, fontSize: 48, lineHeight: 1.15, letterSpacing: '-0.01em',
      }}>
        {chunk.words.map((i) => {
          const w = words[i];
          const on = t >= w.start - 0.03;
          const now = on && t < endOf(i) + 0.05 && !(i + 1 < words.length && t >= words[i + 1].start - 0.03);
          return (
            <span key={i} style={{
              color: now ? lit : on ? (somber ? alpha('#ffffff', 0.7) : C.ink) : alpha('#ffffff', 0.38),
              textShadow: now ? `0 0 22px ${alpha(lit, 0.7)}` : undefined,
            }}>
              {w.text}
            </span>
          );
        })}
      </div>
    </div>
  );
};
