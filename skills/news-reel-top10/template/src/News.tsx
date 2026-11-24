import React from 'react';
import {AbsoluteFill, Audio, Sequence, getStaticFiles, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {Backdrop, TopBar} from './kit/Backdrop';
import {Captions} from './kit/Captions';
import {Hook, Outro} from './scenes/Bookends';
import {StoryCard} from './scenes/StoryCard';
import {C, EASE, category, ramp} from './theme';
import {LINES, SEGMENTS, STORIES, TOTAL, VO_AT, lineEnd} from './timeline';

const OUTRO = LINES.length - 1;
const colorOf = (seg: number) => (seg >= 1 && seg <= STORIES.length ? category(STORIES[seg - 1].category).color : seg === 0 ? '#facc15' : C.live);
const segmentAt = (f: number) => Math.max(0, SEGMENTS.findIndex((s) => f >= s.from && f < s.to));

// a colour panel sweeps up over the cut into every story and off again, except into a story about deaths
const Wipe: React.FC<{f: number}> = ({f}) => {
  const i = SEGMENTS.findIndex((s, k) => k > 0 && f >= s.from - 7 && f < s.from + 9);
  if (i < 1 || STORIES[i - 1]?.tone === 'somber') return null;
  const s = SEGMENTS[i].from;
  const y = f < s ? 1 - ramp(f, s - 7, 7, EASE.inQuad) : -ramp(f, s, 9, EASE.out);
  return <AbsoluteFill style={{background: colorOf(i), transform: `translateY(${(y * 100).toFixed(2)}%)`}} />;
};

// effects: real CC0 recordings (public/audio/sfx-real), rotated so no recording repeats back to back
const WHOOSH = ['whoosh-tshirt-whip', 'whoosh-stick-swing', 'whoosh-low-air', 'whoosh-broomstick-soft', 'whoosh-rope', 'whoosh-stick-soft', 'whoosh-spatula'];
const HIT = ['hit-punch-land-soft', 'hit-bed-thump', 'hit-carpet-step', 'hit-wood-log', 'hit-acoustic-kick'];
const POP = ['pop-mouth', 'pop-ui', 'pop-bubble', 'pop-cork'];
const LEAD: Record<string, number> = {
  'whoosh-broomstick-soft': 4, 'whoosh-low-air': 3, 'whoosh-rope': 4, 'whoosh-spatula': 3, 'whoosh-stick-soft': 3, 'whoosh-stick-swing': 2,
  'whoosh-tshirt-whip': 6, 'riser-cymbal-swell': 33, 'riser-reversed-cymbal': 40, 'hit-wood-log': 3, 'hit-bed-thump': 2, 'pop-bubble': 1, 'pop-cork': 1,
};
type Cue = {at: number; file: string; volume: number};
const CUES: Cue[] = [
  {at: 2, file: 'hit-acoustic-kick', volume: 0.32},
  {at: 2, file: 'whoosh-stick-swing', volume: 0.22},
  ...SEGMENTS.slice(1, OUTRO).flatMap((s, k) => STORIES[k].tone === 'somber' ? [] : [
    {at: s.from, file: WHOOSH[k % WHOOSH.length], volume: 0.3},
    {at: s.from + 6, file: HIT[k % HIT.length], volume: 0.26},
    {at: s.from + 10, file: POP[k % POP.length], volume: 0.13},
  ]),
  {at: SEGMENTS[OUTRO].from, file: 'whoosh-spatula', volume: 0.2},
  {at: SEGMENTS[OUTRO].from + 6, file: 'chime-music-box', volume: 0.2},
  {at: SEGMENTS[OUTRO].from + 6, file: 'hit-acoustic-kick', volume: 0.28},
];

// the music (licensed separately, not in git) and the voice lines play only once their files exist in public/
const PRESENT = new Set(getStaticFiles().map((s) => s.name));
const MUSIC = 0.2;
const DUCKED = 0.05;
const SOMBER = SEGMENTS.filter((_, i) => STORIES[i - 1]?.tone === 'somber');
const musicVolume = (f: number) => {
  const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
  const duck = Math.max(...VO_AT.map((a, i) => interpolate(f, [a - 10, a - 2, lineEnd(i) + 2, lineEnd(i) + 10], [0, 1, 1, 0], clamp)));
  const fade = interpolate(f, [0, 6, TOTAL - 24, TOTAL], [0, 1, 1, 0], clamp);
  // the music all but drops out under a story about deaths
  const dip = Math.max(0, ...SOMBER.map((s) => interpolate(f, [s.from - 24, s.from - 8, s.to - 8, s.to + 8], [0, 1, 1, 0], clamp)));
  return (MUSIC + (DUCKED - MUSIC) * duck) * fade * (1 - 0.65 * dip);
};

export const News: React.FC<{music: boolean}> = ({music}) => {
  const f = useCurrentFrame();
  const seg = segmentAt(f);
  const color = colorOf(seg);
  const done = seg === 0 ? 0 : Math.min(STORIES.length, seg - 1 + ramp(f, SEGMENTS[seg].from, SEGMENTS[seg].to - SEGMENTS[seg].from));
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Backdrop f={f} color={color} />
      {seg === 0 && <Hook f={f} />}
      {seg >= 1 && seg <= STORIES.length && <StoryCard f={f} from={SEGMENTS[seg].from} line={seg} story={STORIES[seg - 1]} />}
      {seg === OUTRO && <Outro f={f} from={SEGMENTS[seg].from} />}
      {seg >= 1 && seg <= STORIES.length && (
        <TopBar f={f} done={done} color={color} rank={STORIES[seg - 1].rank} from={SEGMENTS[seg].from} somber={STORIES[seg - 1].tone === 'somber'} />
      )}
      {seg >= 1 && seg <= STORIES.length && <Captions f={f} line={seg} color={color} />}
      <Wipe f={f} />
      {music && PRESENT.has('audio/music.mp3') && <Audio src={staticFile('audio/music.mp3')} volume={musicVolume} loop loopVolumeCurveBehavior="extend" />}
      {LINES.filter((l) => PRESENT.has(l.file)).map((l) => (
        <Sequence key={l.line} from={VO_AT[l.line]}>
          <Audio src={staticFile(l.file)} />
        </Sequence>
      ))}
      {CUES.map((c, i) => (
        <Sequence key={i} from={Math.max(0, c.at - (LEAD[c.file] ?? 0))}>
          <Audio src={staticFile(`audio/sfx-real/${c.file}.wav`)} volume={c.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
