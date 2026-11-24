import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Shot} from '../kit/Media';
import {C, DISPLAY, EASE, HEAD, SANS, alpha, mix, ramp} from '../theme';
import {EDITION, STORIES} from '../timeline';

// the opening picture of every story but the somber ones, cut fast behind the hook
const LEADS = STORIES.filter((s) => s.tone !== 'somber').flatMap((s) => s.media.slice(0, 1));
const CUT = 9;
const TEASER = STORIES.filter((s) => s.tone !== 'somber').at(-1);

// frame 0: "ТОП 10" (or 5) slams in over the night's pictures; everything stays inside the strip every platform leaves
// clear and inside the 3:4 crop of the profile grid, so the frame at about 1.5 s works as the cover
export const Hook: React.FC<{f: number}> = ({f}) => {
  const slam = ramp(f, 0, 9, EASE.snappy);
  const sub = ramp(f, 8, 12, EASE.out);
  const tease = ramp(f, 12, 12, EASE.out);
  const split = (1 - ramp(f, 0, 14, EASE.out)) * 18 + Math.max(0, Math.sin(f * 1.7)) * (f % 37 < 3 ? 10 : 0);
  const k = Math.floor(f / CUT);
  // "ТОП" over a giant story count, drawn three times for the red/cyan split
  const title = (dx: number, color: string, mode?: 'screen') => (
    <div style={{
      position: 'absolute', left: 0, right: 0, top: 330, textAlign: 'center', fontFamily: DISPLAY, fontWeight: 900, lineHeight: 0.86,
      letterSpacing: '-0.06em', color, mixBlendMode: mode, transform: `translateX(${dx.toFixed(1)}px) scale(${mix(1.6, 1, slam).toFixed(4)})`,
    }}>
      <div style={{fontSize: 200}}>ТОП</div>
      <div style={{fontSize: 420}}>{STORIES.length}</div>
    </div>
  );
  return (
    <AbsoluteFill>
      {LEADS.length > 0 && <Shot key={k} m={LEADS[k % LEADS.length]} f={f} from={k * CUT} to={k * CUT + CUT} zoom={-0.12} />}
      <AbsoluteFill style={{background: alpha(C.bg, 0.55)}} />
      {title(-split, '#ff2d55', 'screen')}
      {title(split, '#22d3ee', 'screen')}
      {title(0, C.ink)}
      <div style={{position: 'absolute', left: 0, right: 0, top: 900, textAlign: 'center', opacity: sub, transform: `translateY(${((1 - sub) * 40).toFixed(1)}px)`}}>
        <div style={{fontFamily: HEAD, fontWeight: 700, fontSize: 104, lineHeight: 1, color: '#facc15', textTransform: 'uppercase', textShadow: `0 0 40px ${alpha('#facc15', 0.5)}`}}>
          {EDITION.label}
        </div>
        <div style={{marginTop: 22, fontFamily: SANS, fontWeight: 800, fontSize: 44, color: C.ink, letterSpacing: '0.04em'}}>сүүлийн 48 цагт</div>
        <div style={{marginTop: 14, fontFamily: SANS, fontWeight: 600, fontSize: 28, color: alpha(C.ink, 0.75)}}>{EDITION.asOf}</div>
      </div>
      {TEASER && (
        <div style={{position: 'absolute', left: 96, top: 1180, width: 888, opacity: tease, transform: `translateY(${((1 - tease) * 30).toFixed(1)}px)`}}>
          <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 26, letterSpacing: '0.12em', color: '#facc15', textShadow: `0 2px 8px ${alpha('#000000', 0.85)}`}}>ЭНЭ ДУГААРТ</div>
          <div style={{
            marginTop: 8, fontFamily: HEAD, fontWeight: 700, fontSize: 60, lineHeight: 1.12, textTransform: 'uppercase', color: C.ink,
            textShadow: `0 2px 4px ${alpha('#000000', 0.9)}, 0 3px 18px ${alpha('#000000', 0.75)}`,
          }}>
            {TEASER.headline}
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};

// last frames: the night's pictures drifting by, blurred and dark, under who made it (the voice asks to follow)
export const Outro: React.FC<{f: number; from: number}> = ({f, from}) => {
  const a = ramp(f, from + 4, 14, EASE.back);
  const b = ramp(f, from + 12, 12, EASE.out);
  const cta = ramp(f, from + 22, 12, EASE.out);
  const k = Math.floor((f - from) / 26);
  return (
    <AbsoluteFill style={{alignItems: 'center'}}>
      {LEADS.length > 0 && (
        <Shot key={k} m={LEADS[k % LEADS.length]} f={f} from={from + k * 26} to={from + k * 26 + 26} zoom={0.06} style={{filter: 'blur(26px) saturate(1.2)', scale: '1.2'}} />
      )}
      <AbsoluteFill style={{background: alpha(C.bg, 0.6)}} />
      <div style={{position: 'absolute', top: 600, textAlign: 'center', transform: `scale(${a.toFixed(4)})`, opacity: Math.min(1, a * 2)}}>
        <div style={{fontFamily: HEAD, fontWeight: 700, fontSize: 112, lineHeight: 1.02, textTransform: 'uppercase', color: C.ink,
          textShadow: `0 6px 30px ${alpha('#000000', 0.6)}`}}>Өдөр бүр<br />шинэ мэдээ</div>
      </div>
      <div style={{position: 'absolute', top: 880, textAlign: 'center', opacity: b, transform: `translateY(${((1 - b) * 30).toFixed(1)}px)`}}>
        <div style={{fontFamily: DISPLAY, fontWeight: 900, fontSize: 120, lineHeight: 1, color: '#facc15', letterSpacing: '-0.03em', textShadow: `0 6px 30px ${alpha('#000000', 0.6)}`}}>
          AI TV
        </div>
        <div style={{marginTop: 48, fontFamily: SANS, fontWeight: 700, fontSize: 28, color: alpha(C.ink, 0.72)}}>Эх сурвалж, зургийн эрх: коммент дээр</div>
      </div>
      <div style={{
        position: 'absolute', top: 1180, textAlign: 'center', fontFamily: SANS, color: C.ink, opacity: cta, transform: `translateY(${((1 - cta) * 30).toFixed(1)}px)`,
        textShadow: `0 4px 20px ${alpha('#000000', 0.6)}`,
      }}>
        <div style={{fontWeight: 800, fontSize: 46}}>Найздаа илгээгээрэй</div>
        <div style={{marginTop: 12, fontWeight: 700, fontSize: 40}}>Аль нь гайхшруулав? 1–{STORIES.length} гэж бичээрэй</div>
      </div>
    </AbsoluteFill>
  );
};

export const StoryEnd: React.FC = () => (
  <AbsoluteFill>
    <div style={{position: 'absolute', left: 96, top: 1290, width: 888, padding: '24px 0', borderRadius: 18, background: alpha(C.bg, 0.72), textAlign: 'center', fontFamily: SANS}}>
      <div style={{fontWeight: 800, fontSize: 44, color: '#facc15'}}>Бүтэн ТОП {STORIES.length} — Reels дээр</div>
      <div style={{marginTop: 6, fontWeight: 700, fontSize: 30, color: C.ink}}>@mongolianaitv профайл руу орж үзээрэй</div>
    </div>
  </AbsoluteFill>
);
