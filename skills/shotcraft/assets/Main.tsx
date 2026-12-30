import React from 'react';
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { TransitionSeries, linearTiming, type TransitionPresentation } from '@remotion/transitions';
import { fade } from '@remotion/transitions/fade';
import { slide } from '@remotion/transitions/slide';
import { wipe } from '@remotion/transitions/wipe';

// 여기만 고친다. img: public/ 안의 파일(없으면 bg 색), sec: 화면에 머무는 초, next: 다음 장면으로 가는 전환
type Scene = { img?: string; bg: string; text: string; sec: number; next?: 'fade' | 'slide' | 'wipe' | 'cut' };
const SCENES: Scene[] = [
  { bg: '#173b3f', text: '첫 장면 글', sec: 3, next: 'slide' },
  { bg: '#4a2c2a', text: '둘째 장면 글', sec: 3, next: 'wipe' },
  { bg: '#22304f', text: '셋째 장면 글', sec: 3 },
];
const T = 15; // 전환 길이(프레임). 전환 동안 두 장면이 겹쳐 전체가 그만큼 짧아진다
const FPS = 30;

const look = (n: Scene['next']): TransitionPresentation<any> =>
  n === 'slide' ? slide({ direction: 'from-right' }) : n === 'wipe' ? wipe({ direction: 'from-left' }) : fade();
const joined = SCENES.slice(0, -1).filter((s) => s.next && s.next !== 'cut').length;
export const DURATION = SCENES.reduce((a, s) => a + Math.round(s.sec * FPS), 0) - joined * T;

const View: React.FC<{ s: Scene; i: number }> = ({ s, i }) => {
  const f = useCurrentFrame();
  const { durationInFrames, height, width } = useVideoConfig();
  const tall = height > width;
  const z = interpolate(f, [0, durationInFrames], i % 2 ? [1.08, 1] : [1, 1.08]); // 천천히 다가가기 / 물러나기
  const p = interpolate(f, [T, T + 14], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill style={{ background: s.bg, overflow: 'hidden' }}>
      {s.img && <Img src={staticFile(s.img)} style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})` }} />}
      {s.text && (
        <div style={{ position: 'absolute', left: '7%', right: '7%', bottom: tall ? '30%' : '9%', textAlign: 'center', opacity: p, transform: `translateY(${(1 - p) * 30}px)` }}>
          <span style={{ display: 'inline-block', padding: '14px 32px', background: 'rgba(0,0,0,.62)', borderRadius: 14, color: '#fff', fontFamily: 'NotoKR', fontWeight: 700, fontSize: tall ? 64 : 58, lineHeight: 1.35, wordBreak: 'keep-all' }}>{s.text}</span>
        </div>
      )}
    </AbsoluteFill>
  );
};

export const Main: React.FC = () => (
  <TransitionSeries>
    {SCENES.flatMap((s, i) => [
      <TransitionSeries.Sequence key={`s${i}`} durationInFrames={Math.round(s.sec * FPS)}>
        <View s={s} i={i} />
      </TransitionSeries.Sequence>,
      ...(i < SCENES.length - 1 && s.next && s.next !== 'cut'
        ? [<TransitionSeries.Transition key={`t${i}`} presentation={look(s.next)} timing={linearTiming({ durationInFrames: T })} />]
        : []),
    ])}
  </TransitionSeries>
);
