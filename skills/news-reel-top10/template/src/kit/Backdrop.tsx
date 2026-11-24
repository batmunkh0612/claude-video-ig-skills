import React from 'react';
import {AbsoluteFill} from 'remotion';
import {C, DISPLAY, EASE, SANS, alpha, mix, rand, ramp} from '../theme';
import {EDITION, STORIES} from '../timeline';

// flat near-black ground with a few dots drifting up in the story's colour
export const Backdrop: React.FC<{f: number; color: string}> = ({f, color}) => (
  <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
    {Array.from({length: 40}, (_, i) => (
      <div key={i} style={{
        position: 'absolute', left: rand(i) * 1080, top: (((rand(i + 99) * 1920 - f * (0.4 + rand(i + 7))) % 1920) + 1920) % 1920,
        width: 3, height: 3, borderRadius: 2, background: alpha(color, 0.35),
      }} />
    ))}
  </AbsoluteFill>
);

// the row between Instagram's back arrow and "+" (y 146-218, x 200-880 on a tall iPhone): the story's rank slamming
// in, then the edition, LIVE dot and ten segments for the countdown
export const TopBar: React.FC<{f: number; done: number; color: string; rank: number; from: number; somber: boolean}> = ({f, done, color, rank, from, somber}) => {
  const slam = somber ? ramp(f, from + 4, 24, EASE.smooth) : ramp(f, from + 4, 10, EASE.snappy);
  const move = somber ? 1 : slam;
  return (
    <div style={{position: 'absolute', left: 200, right: 200, top: 146, height: 72, display: 'flex', alignItems: 'center', gap: 22}}>
      <div style={{
        fontFamily: DISPLAY, fontWeight: 900, fontSize: 76, lineHeight: 0.84, letterSpacing: '-0.06em', color, opacity: Math.min(1, slam * 1.5),
        transform: `translateX(${((1 - move) * -80).toFixed(1)}px) scale(${mix(1.3, 1, move).toFixed(4)}) skewX(${mix(-14, -6, move).toFixed(2)}deg)`,
        transformOrigin: '0% 60%', filter: move < 0.95 ? `blur(${((1 - move) * 10).toFixed(1)}px)` : undefined,
        textShadow: `0 3px 12px ${alpha('#000000', 0.5)}, 0 8px 30px ${alpha('#000000', 0.55)}`,
      }}>
        <span style={{fontSize: 38, verticalAlign: 'top', letterSpacing: 0}}>#</span>
        {rank}
      </div>
      <div style={{flex: 1, display: 'flex', flexDirection: 'column', gap: 11}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 11, fontFamily: SANS, fontWeight: 800, fontSize: 21, color: C.ink, letterSpacing: '0.08em',
          textShadow: `0 2px 8px ${alpha('#000000', 0.85)}`}}>
          <div style={{width: 11, height: 11, borderRadius: 6, background: C.live, opacity: Math.floor(f / 15) % 2 ? 1 : 0.35, boxShadow: `0 0 12px ${C.live}`}} />
          <span>{EDITION.label}</span>
          <span style={{fontFamily: DISPLAY, fontWeight: 800, fontSize: 19, color: alpha(C.ink, 0.75)}}>ТОП {STORIES.length}</span>
        </div>
        <div style={{display: 'flex', gap: 6}}>
          {Array.from({length: STORIES.length}, (_, i) => {
            const fill = Math.min(1, Math.max(0, done - i));
            return (
              <div key={i} style={{flex: 1, height: 6, borderRadius: 3, background: alpha('#ffffff', 0.25), overflow: 'hidden'}}>
                <div style={{width: `${(fill * 100).toFixed(1)}%`, height: '100%', background: color, boxShadow: `0 0 10px ${alpha(color, 0.8)}`}} />
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
};
