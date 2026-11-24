import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Media, tag} from '../kit/Media';
import {C, EASE, HEAD, SANS, alpha, ramp} from '../theme';
import {SEGMENTS, type Story, VO_AT, anchorFrames, lineEnd} from '../timeline';

// right under the rank and the countdown, which sit between Instagram's top icons; 96 px in from the sides, because a
// tall phone crops about 47 px off each side of the frame
const HEADLINE = {left: 96, top: 290, width: 888};

// one story: its pictures fill the screen, timed to the words that name them, with the headline over them and the
// picture's АРХИВ or ЖИШЭЭ tag under it
export const StoryCard: React.FC<{f: number; from: number; line: number; story: Story}> = ({f, from, line, story}) => {
  const at = VO_AT[line];
  const shots = story.media;
  const shotAt = anchorFrames(line, shots.map((m) => m.word), (n) => (n ? at + (n * (lineEnd(line) - at)) / shots.length : from), `#${story.rank}: media`);
  // the tag changes halfway through the 12-frame crossfade, so it never names the picture that is still fading out
  const now = shots[Math.max(0, shotAt.filter((s) => f >= s + 6).length - 1)];
  const size = story.headline.length > 40 ? 64 : 72;
  return (
    <AbsoluteFill>
      <Media f={f} media={shots} starts={shotAt} end={SEGMENTS[line].to} somber={story.tone === 'somber'} />
      <div style={{position: 'absolute', ...HEADLINE}}>
        <div style={{display: 'flex', flexWrap: 'wrap', columnGap: 18}}>
          {story.headline.split(' ').map((w, i) => {
            const e = ramp(f, from + 8 + i * 2, 10, EASE.out);
            return (
              <span key={i} style={{
                fontFamily: HEAD, fontWeight: 700, fontSize: size, lineHeight: 1.12, textTransform: 'uppercase', color: C.ink, display: 'inline-block',
                textShadow: `0 2px 4px ${alpha('#000000', 0.9)}, 0 3px 18px ${alpha('#000000', 0.75)}`, opacity: e, transform: `translateY(${((1 - e) * 30).toFixed(1)}px)`,
              }}>
                {w}
              </span>
            );
          })}
        </div>
        {now && (
          <div style={{
            display: 'inline-block', marginTop: 12, padding: '4px 12px', borderRadius: 8, background: alpha(C.bg, 0.55),
            fontFamily: SANS, fontWeight: 800, fontSize: 24, letterSpacing: '0.12em', color: C.ink, opacity: ramp(f, from + 14, 10),
          }}>
            {tag(now)}
          </div>
        )}
        {story.update && (
          <div style={{
            width: 'fit-content', marginTop: 12, padding: '6px 14px', borderRadius: 8, background: '#facc15',
            fontFamily: SANS, fontWeight: 800, fontSize: 26, color: C.bg, opacity: ramp(f, from + 18, 10),
          }}>
            ШИНЭЧЛЭЛ {story.update}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
