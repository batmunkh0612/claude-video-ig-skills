import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, getStaticFiles, staticFile} from 'remotion';
import {C, EASE, alpha, ramp} from '../theme';
import {FPS, type Media as Item} from '../timeline';

const FADE = 12;
// a picture not in public/ yet is skipped, so a new edition can be previewed before its pictures are found
const PRESENT = new Set(getStaticFiles().map((s) => s.name));
const isClip = (m: Item) => m.file.endsWith('.mp4');
export const tag = (m: Item) => `${m.kind === 'file' ? 'АРХИВ' : 'ЖИШЭЭ'} ${isClip(m) ? 'БИЧЛЭГ' : 'ЗУРАГ'}`;

// one photo or clip filling the screen from frame `from`; a photo zooms slowly about its subject, in for a positive
// zoom and out for a negative one
export const Shot: React.FC<{m: Item; f: number; from: number; to: number; zoom: number; style?: React.CSSProperties}> = ({m, f, from, to, zoom, style}) => {
  const k = ramp(f, from, to - from);
  if (!PRESENT.has(m.file)) return null;
  const fill: React.CSSProperties = {position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', objectPosition: m.focus, ...style};
  if (isClip(m)) {
    return (
      <Sequence from={from} durationInFrames={to - from + 1} layout="none">
        <OffthreadVideo src={staticFile(m.file)} muted trimBefore={Math.round((m.from ?? 0) * FPS)} style={fill} />
      </Sequence>
    );
  }
  return <Img src={staticFile(m.file)} style={{...fill, transformOrigin: m.focus, transform: `scale(${(1 + Math.abs(zoom) * (zoom > 0 ? k : 1 - k)).toFixed(4)})`}} />;
};

// the story's pictures fill the whole screen one after another, each fading into the next, darkened at the top and
// the bottom so the headline, the captions and the platform's own buttons stay readable
export const Media: React.FC<{f: number; media: Item[]; starts: number[]; end: number; somber: boolean}> = ({f, media, starts, end, somber}) => (
  <AbsoluteFill>
    {media.map((m, i) => {
      const s = starts[i];
      const e = (starts[i + 1] ?? end) + FADE;
      if (f < s || f > e) return null;
      return (
        <Shot key={`${m.file}-${i}`} m={m} f={f} from={s} to={e} zoom={(somber ? 0.04 : 0.08) * (i % 2 ? -1 : 1)} style={{
          opacity: i ? ramp(f, s, FADE, EASE.smooth) : 1, filter: somber ? 'saturate(0.5)' : undefined,
        }} />
      );
    })}
    <AbsoluteFill style={{
      background: `linear-gradient(180deg, ${alpha(C.bg, 0.78)} 0px, ${alpha(C.bg, 0.5)} 380px, ${alpha(C.bg, 0)} 660px, ${alpha(C.bg, 0)} 1240px, ${alpha(C.bg, 0.5)} 1560px, ${alpha(C.bg, 0.85)} 1920px)`,
    }} />
  </AbsoluteFill>
);
