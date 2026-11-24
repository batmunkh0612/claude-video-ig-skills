import {getInputProps} from 'remotion';
import worldEdition from '../editions/world/edition.json';
import worldLines from '../editions/world/lines.json';
import worldStories from '../editions/world/stories.json';
import mongolEdition from '../editions/mongol/edition.json';
import mongolLines from '../editions/mongol/lines.json';
import mongolStories from '../editions/mongol/stories.json';
import world1Edition from '../editions/world-1/edition.json';
import world1Lines from '../editions/world-1/lines.json';
import world1Stories from '../editions/world-1/stories.json';
import world2Edition from '../editions/world-2/edition.json';
import world2Lines from '../editions/world-2/lines.json';
import world2Stories from '../editions/world-2/stories.json';
import world3Edition from '../editions/world-3/edition.json';
import world3Lines from '../editions/world-3/lines.json';
import world3Stories from '../editions/world-3/stories.json';
import mongol1Edition from '../editions/mongol-1/edition.json';
import mongol1Lines from '../editions/mongol-1/lines.json';
import mongol1Stories from '../editions/mongol-1/stories.json';
import mongol2Edition from '../editions/mongol-2/edition.json';
import mongol2Lines from '../editions/mongol-2/lines.json';
import mongol2Stories from '../editions/mongol-2/stories.json';
import mongol3Edition from '../editions/mongol-3/edition.json';
import mongol3Lines from '../editions/mongol-3/lines.json';
import mongol3Stories from '../editions/mongol-3/stories.json';

export const FPS = 30;

export type Word = {text: string; start: number; end: number};
export type Line = {line: number; file: string; caption: string; duration: number; words: Word[]};
export type Media = {
  file: string; // under public/: a 9:16 photo (.jpg) or a video clip (.mp4)
  word: string; // the caption word it comes up on; '' for the first, which opens the card
  focus: string; // the subject's point in the frame, which the slow zoom keeps still
  credit: string; // printed in the post's comments, not on screen
  kind: 'file' | 'illustration'; // labelled "Архив" or "Жишээ" on screen
  from?: number; // seconds into a clip
};
export type Story = {
  rank: number;
  category: string;
  headline: string;
  tone?: 'somber'; // deaths: no slam, no effects, music dipped
  update?: string;
  media: Media[];
};

// one template, two editions: --props='{"edition":"mongol"}' picks the Mongolian news, the world news is the default
const EDITIONS = {
  world: {...worldEdition, lines: worldLines, stories: worldStories},
  mongol: {...mongolEdition, lines: mongolLines, stories: mongolStories},
  // three five-story world reels, each voiced whole (hook and outro included)
  'world-1': {...world1Edition, lines: world1Lines, stories: world1Stories},
  'world-2': {...world2Edition, lines: world2Lines, stories: world2Stories},
  'world-3': {...world3Edition, lines: world3Lines, stories: world3Stories},
  // and three Mongolian ones
  'mongol-1': {...mongol1Edition, lines: mongol1Lines, stories: mongol1Stories},
  'mongol-2': {...mongol2Edition, lines: mongol2Lines, stories: mongol2Stories},
  'mongol-3': {...mongol3Edition, lines: mongol3Lines, stories: mongol3Stories},
};
const edition = EDITIONS[(getInputProps() as {edition?: keyof typeof EDITIONS}).edition ?? 'world'];
export const EDITION = {label: edition.label, asOf: edition.asOf};

// line 0 is the hook, lines 1-N the stories from #N to #1, line N+1 the outro
export const LINES = edition.lines as Line[];
export const STORIES = (edition.stories as Story[]).slice().sort((a, b) => b.rank - a.rank);

const GAP = 7; // frames of air before each line
const END_HOLD = 60;
export const LEAD_IN = 8; // a segment starts this many frames before its line

export const VO_AT: number[] = [];
LINES.forEach((_, i) => {
  const prevEnd = i === 0 ? 0 : VO_AT[i - 1] + Math.round(LINES[i - 1].duration * FPS);
  // a story about deaths gets 20 more frames of silence before the next segment wipes in
  VO_AT.push(prevEnd + (i === 0 ? 4 : GAP + LEAD_IN + (STORIES[i - 2]?.tone === 'somber' ? 20 : 0)));
});
export const lineEnd = (i: number) => VO_AT[i] + Math.round(LINES[i].duration * FPS);
export const spokenAt = (line: number, i: number) => VO_AT[line] + Math.round((LINES[line].words[i]?.start ?? 0) * FPS);

export const SEGMENTS = LINES.map((_, i) => ({
  from: i === 0 ? 0 : VO_AT[i] - LEAD_IN,
  to: i + 1 < LINES.length ? VO_AT[i + 1] - LEAD_IN : lineEnd(i) + END_HOLD,
}));
export const TOTAL = SEGMENTS[SEGMENTS.length - 1].to;
export const STORY_CLIP = lineEnd(1);

// the frame on which the narrator reaches each anchor (the first letters of a caption word, looked for in order); a
// missing anchor takes fallback(k)
export const anchorFrames = (line: number, anchors: (string | null | undefined)[], fallback: (k: number) => number, label: string) => {
  let after = 0;
  return anchors.map((anchor, k) => {
    if (!anchor) return fallback(k);
    after = LINES[line].words.findIndex((w, i) => i >= after && w.text.startsWith(anchor));
    if (after < 0) throw new Error(`${label} ${k} waits for "${anchor}", which line ${line} never says`);
    return spokenAt(line, after) - 4;
  });
};
