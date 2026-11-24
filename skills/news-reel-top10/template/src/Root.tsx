import React from 'react';
import {Composition} from 'remotion';
import {News} from './News';
import {StoryEnd} from './scenes/Bookends';
import {FPS, STORY_CLIP, TOTAL} from './timeline';

export const Root: React.FC = () => (
  <>
    <Composition id="NewsTop10" component={News} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} defaultProps={{music: true}} />
    <Composition id="StoryEnd" component={StoryEnd} durationInFrames={STORY_CLIP} fps={FPS} width={1080} height={1920} />
  </>
);
