import React from 'react';
import { Easing, interpolate } from 'remotion';
import { INK } from './Character';
import { FLOOR_Y, H, rnd, W } from './Backgrounds';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

export type FxSpec =
  /** Fireball streaking from the top corner to (x, y); lands at `hitAt` seconds into the shot. */
  | { type: 'meteor'; x?: number; y?: number; hitAt?: number; size?: number }
  /** White flash + shockwave ring + debris at (x, y), `at` seconds into the shot. */
  | { type: 'impact'; x?: number; y?: number; at?: number }
  | { type: 'moneyRain' }
  | { type: 'rain' }
  | { type: 'snow' }
  | { type: 'alarm' }
  | { type: 'glitch' }
  | { type: 'ufo'; x?: number; beam?: boolean }
  | { type: 'speedLines' }
  | { type: 'vignette'; color?: string }
  /** Northern lights: waving curtains across the top of the sky. `colors` top-to-bottom tints, `y` = lower edge. */
  | { type: 'aurora'; colors?: string[]; y?: number; strength?: number }
  /** An object (phone) flying in an arc from `from` to `to`, starting `at` seconds in, lasting `dur`. */
  | { type: 'throwObj'; from: [number, number]; to: [number, number]; at?: number; dur?: number }
  /** Bright screen glow at (x, y): what the zombies chase. */
  | { type: 'glow'; x: number; y: number; r?: number }
  /** A comet: glowing head at (x, y) with a long two-part tail pointing along `angle` degrees (0 = right).
   *  `inside: true` = Earth is inside the tail: a faint blue-green haze over the whole sky instead. */
  | { type: 'comet'; x?: number; y?: number; angle?: number; length?: number; size?: number; inside?: boolean }
  /** Thick night clouds drifting across the top of the frame (bottom edge at `y`). */
  | { type: 'clouds'; y?: number; color?: string }
  /** A giant riveted storage tank standing on the floor at x. `streaks` = brown leak streaks down the seams,
   *  `painted` = the streaks painted over (darker brown bands), `bulge` 0..1 = the sides swell and tremble,
   *  `burst` = the side splits and brown syrup gushes out. `back: true` draws it behind the cast. */
  | { type: 'tank'; x?: number; scale?: number; label?: string; streaks?: boolean; painted?: boolean; bulge?: number; burst?: boolean; back?: boolean;
      /** `wood` = a wooden vat: vertical staves held by iron hoops, no rivets; `slip` = one hoop has slid down and tilted. */
      wood?: boolean; slip?: boolean; fluid?: string }
  /** Brown syrup over the bottom of the frame up to `level` (y). `wave` = a tall wave sweeps in from the left
   *  during the shot; `rise` = seconds to rise from the bottom; `color` override. */
  | { type: 'flood'; level?: number; wave?: boolean; rise?: number; color?: string; back?: boolean; foam?: boolean }
  /** A pine forest on the ground line. `fallen` = every tree knocked flat, pointing away from `center` (x);
   *  trees within `poles` px of the center stand stripped like telegraph poles. `burnt` darkens it. */
  | { type: 'forest'; fallen?: boolean; center?: number; poles?: number; burnt?: boolean; y?: number; back?: boolean }
  /** Thick yellow-grey coal smog over the whole frame. `density` 0..1 (1 = you can barely see the cast),
   *  `thicken` = seconds to grow from 0 to `density`, `lamps` = [x, y] points that glow through it (street lamps, flares),
   *  `color` override. Drawn in front of the cast unless `back: true`. */
  /** Side view of an earthen dam: lake on the left up to `level` (y), the embankment at `x`, the valley on the right.
   *  `lowered` = flattened crest with a road; `screen` = clogged grate in the spillway; `overflow` = water pouring over
   *  the crest; `breach` = the middle washes out and the lake rushes right. */
  | { type: 'dam'; x?: number; level?: number; lowered?: boolean; screen?: boolean; overflow?: boolean; breach?: boolean; back?: boolean }
  /** A cargo ship side-on, sitting in the water at y (waterline). `fire` = flames on deck + a black smoke column;
   *  `label` on the hull; `scale`, `facing` (-1 flips). */
  | { type: 'ship'; x?: number; y?: number; scale?: number; fire?: boolean; label?: string; color?: string; facing?: number; back?: boolean }
  /** Wildfire: a wall of flames along the ground line (`y`, default FLOOR_Y) of height `h`, sky tinted orange,
   *  flying embers; `whirl` = a spinning fire tornado at x=whirl; `front` 0..1 = how much of the width burns (from the left). */
  | { type: 'wildfire'; y?: number; h?: number; whirl?: number; front?: number; embers?: boolean; back?: boolean }
  /** A flock of emus running across the ground line: `count` birds, `dir` 1 = to the right, -1 = left,
   *  `speed` px/frame, `y` ground line, `scale`. */
  | { type: 'emus'; count?: number; dir?: number; speed?: number; y?: number; scale?: number; back?: boolean }
  /** A small quadcopter drone hovering at (x, y), bobbing; `blink` red light. */
  | { type: 'drone'; x?: number; y?: number; scale?: number; back?: boolean }
  /** A lake (surface at `level`) with a giant whirlpool at x; `barges` boxes circling the funnel; `drain` 0..1 how far
   *  the lake has emptied (the surface drops toward the floor); `fall` = a waterfall pouring in from the left edge. */
  | { type: 'whirlpool'; x?: number; level?: number; barges?: number; drain?: number; fall?: boolean; back?: boolean }
  /** Smoking ground: zig-zag cracks along the ground line `y` with steam plumes rising; `glow` = orange light in the
   *  cracks; `hole` = x of a sinkhole (dark pit with an orange glow and a thick plume); `count` plumes; `dead` = bare grey trees. */
  | { type: 'vents'; y?: number; count?: number; glow?: boolean; hole?: number; holeW?: number; dead?: boolean; back?: boolean }
  /** Cut-away of the ground from `y` down: soil layers, coal seams with mine tunnels, and fire creeping along them.
   *  `spread` 0..1 = how far the fire has crept (from the left), `grow` = seconds to animate spread from 0. */
  | { type: 'underground'; y?: number; spread?: number; grow?: number; back?: boolean }
  | { type: 'smog'; density?: number; thicken?: number; lamps?: [number, number][]; color?: string; back?: boolean };

/** Camera shake offset for a shot that contains an impact (or `shake: true`). */
export const shakeAt = (t: number, fps: number, startSec: number, strength = 1) => {
  const local = t - startSec * fps;
  if (local < 0) return { x: 0, y: 0 };
  const decay = Math.exp(-local / 12) * 26 * strength;
  return { x: Math.sin(local * 2.7) * decay, y: Math.cos(local * 3.3) * decay };
};

const Meteor: React.FC<{ f: number; fps: number; x: number; y: number; hitAt: number; size: number }> = ({ f, fps, x, y, hitAt, size }) => {
  // Starts just inside the top-right corner so it reads from the first frame of the shot.
  const p = interpolate(f, [0, hitAt * fps], [0, 1], { ...clamp, easing: Easing.in(Easing.poly(1.4)) });
  if (f > hitAt * fps) return null;
  const sx = W - 60;
  const sy = 120;
  const cx = sx + (x - sx) * p;
  const cy = sy + (y - sy) * p;
  const ang = (Math.atan2(y - sy, x - sx) * 180) / Math.PI;
  const s = size * (0.5 + p * 0.8);
  return (
    <g transform={`translate(${cx} ${cy}) rotate(${ang})`}>
      <path d={`M 0 ${-60 * s} L ${-900 * s} 0 L 0 ${60 * s} Z`} fill="#FF8A3D" opacity={0.85} />
      <path d={`M 0 ${-34 * s} L ${-600 * s} 0 L 0 ${34 * s} Z`} fill="#FFD400" />
      <circle r={70 * s} fill="#6B4A3A" stroke={INK} strokeWidth={8} />
      <circle cx={-20 * s} cy={-18 * s} r={16 * s} fill="#4E3428" />
      <circle cx={18 * s} cy={20 * s} r={12 * s} fill="#4E3428" />
    </g>
  );
};

const Impact: React.FC<{ f: number; fps: number; x: number; y: number; at: number }> = ({ f, fps, x, y, at }) => {
  const local = f - at * fps;
  if (local < 0) return null;
  const flash = interpolate(local, [0, 2, 12], [0, 1, 0], clamp);
  const ring = interpolate(local, [0, 26], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <g>
      <circle cx={x} cy={y} r={ring * 1400} fill="none" stroke="#FFFFFF" strokeWidth={60 * (1 - ring) + 4} opacity={1 - ring} />
      <circle cx={x} cy={y} r={ring * 520} fill="#FFB347" opacity={(1 - ring) * 0.8} />
      {Array.from({ length: 16 }).map((_, i) => {
        const a = (i / 16) * Math.PI * 2 + rnd(i);
        const d = ring * (300 + rnd(i + 4) * 600);
        return (
          <rect
            key={i}
            x={x + Math.cos(a) * d}
            y={y + Math.sin(a) * d - ring * 200 + ring * ring * 400}
            width={26 + rnd(i) * 30}
            height={20 + rnd(i + 1) * 24}
            fill="#5A4636"
            stroke={INK}
            strokeWidth={4}
            transform={`rotate(${local * 12 + i * 30} ${x + Math.cos(a) * d} ${y + Math.sin(a) * d})`}
            opacity={1 - ring * 0.6}
          />
        );
      })}
      <rect width={W} height={H} fill="#FFFFFF" opacity={flash} />
    </g>
  );
};

const MoneyRain: React.FC<{ f: number }> = ({ f }) => (
  <g>
    {Array.from({ length: 26 }).map((_, i) => {
      const y = ((f * (6 + rnd(i) * 6) + rnd(i + 9) * H) % (H + 200)) - 200;
      const x = rnd(i + 3) * W + Math.sin(f / 10 + i) * 40;
      return (
        <g key={i} transform={`translate(${x} ${y}) rotate(${Math.sin(f / 8 + i) * 40})`}>
          <rect x={-60} y={-30} width={120} height={60} rx={6} fill="#5DBB63" stroke={INK} strokeWidth={5} />
          <circle r={18} fill="#8FD694" stroke={INK} strokeWidth={4} />
          <text y={9} textAnchor="middle" fontFamily="ZyloHead" fontWeight={900} fontSize={24} fill={INK}>
            $
          </text>
        </g>
      );
    })}
  </g>
);

const Precip: React.FC<{ f: number; kind: 'rain' | 'snow' }> = ({ f, kind }) => (
  <g>
    {Array.from({ length: kind === 'rain' ? 90 : 70 }).map((_, i) => {
      const speed = kind === 'rain' ? 38 : 4 + rnd(i) * 3;
      const y = ((f * speed + rnd(i) * H) % H);
      const x = (rnd(i + 5) * W + (kind === 'snow' ? Math.sin(f / 15 + i) * 30 : -y * 0.15)) % W;
      return kind === 'rain' ? (
        <line key={i} x1={x} y1={y} x2={x - 10} y2={y + 60} stroke="#A9C8FF" strokeWidth={4} opacity={0.7} />
      ) : (
        <circle key={i} cx={x} cy={y} r={4 + rnd(i) * 6} fill="#FFFFFF" opacity={0.9} />
      );
    })}
  </g>
);

const Ufo: React.FC<{ f: number; x: number; beam: boolean }> = ({ f, x, beam }) => {
  const y = 520 + Math.sin(f / 12) * 20;
  return (
    <g transform={`translate(${x} ${y})`}>
      {beam && <path d="M -70 30 L 70 30 L 300 1100 L -300 1100 Z" fill="#B6FF7A" opacity={0.25 + 0.1 * Math.sin(f / 3)} />}
      <ellipse cx={0} cy={0} rx={220} ry={60} fill="#B9C2D0" stroke={INK} strokeWidth={8} />
      <path d="M -100 -20 Q 0 -150 100 -20 Z" fill="#8FE3FF" stroke={INK} strokeWidth={8} />
      {[-140, -70, 0, 70, 140].map((dx, i) => (
        <circle key={dx} cx={dx} cy={14} r={14} fill={(Math.floor(f / 5) + i) % 2 ? '#FFD400' : '#FF6B4A'} stroke={INK} strokeWidth={4} />
      ))}
    </g>
  );
};

export const FxLayer: React.FC<{ fx: FxSpec[]; f: number; fps: number; layer?: 'back' | 'front' }> = ({ fx, f, fps, layer }) => (
  <g>
    {fx.map((e, i) => {
      if (layer && ('back' in e && e.back ? 'back' : 'front') !== layer) return null;
      switch (e.type) {
        case 'meteor':
          return <Meteor key={i} f={f} fps={fps} x={e.x ?? 560} y={e.y ?? 1300} hitAt={e.hitAt ?? 1.2} size={e.size ?? 1} />;
        case 'impact':
          return <Impact key={i} f={f} fps={fps} x={e.x ?? 560} y={e.y ?? 1300} at={e.at ?? 0} />;
        case 'moneyRain':
          return <MoneyRain key={i} f={f} />;
        case 'rain':
          return <Precip key={i} f={f} kind="rain" />;
        case 'snow':
          return <Precip key={i} f={f} kind="snow" />;
        case 'aurora': {
          const cols = e.colors ?? ['#3DFFB0', '#2FD3FF', '#C04BFF'];
          const base = e.y ?? 760;
          return (
            <g key={i} style={{ mixBlendMode: 'screen' }} opacity={e.strength ?? 0.8}>
              <defs>
                {cols.map((c, k) => (
                  <linearGradient key={k} id={`aur${i}_${k}`} x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0" stopColor={c} stopOpacity={0} />
                    <stop offset="0.75" stopColor={c} stopOpacity={0.75} />
                    <stop offset="1" stopColor={c} stopOpacity={0} />
                  </linearGradient>
                ))}
              </defs>
              {cols.map((_, k) => {
                const pts: string[] = [];
                const yb = base - k * 140;
                for (let x = -40; x <= W + 40; x += 40) {
                  const w = Math.sin(x / 170 + f / 22 + k * 1.7) * 60 + Math.sin(x / 63 - f / 15 + k) * 22;
                  pts.push(`${x},${yb + w}`);
                }
                const top = pts.map((pt) => {
                  const [x, y] = pt.split(',').map(Number);
                  return `${x},${y - 420 - Math.sin(x / 90 + f / 30 + k) * 50}`;
                }).reverse();
                return <polygon key={k} points={[...pts, ...top].join(' ')} fill={`url(#aur${i}_${k})`} />;
              })}
            </g>
          );
        }
        case 'alarm':
          return <rect key={i} width={W} height={H} fill="#FF2D2D" opacity={0.18 + 0.14 * Math.sin(f / 4)} />;
        case 'glitch':
          return (
            <g key={i} opacity={f % 9 < 3 ? 1 : 0}>
              {[0, 1, 2].map((k) => (
                <rect key={k} x={0} y={rnd(Math.floor(f / 3) + k) * H} width={W} height={20 + rnd(f + k) * 60} fill={k ? '#2FFFE0' : '#FF2D8A'} opacity={0.45} />
              ))}
            </g>
          );
        case 'ufo':
          return <Ufo key={i} f={f} x={e.x ?? 540} beam={e.beam ?? true} />;
        case 'speedLines':
          return (
            <g key={i} opacity={0.5}>
              {Array.from({ length: 30 }).map((_, k) => {
                const a = (k / 30) * Math.PI * 2;
                const r0 = 520 + ((f * 20 + k * 40) % 200);
                return (
                  <line key={k} x1={540 + Math.cos(a) * r0} y1={900 + Math.sin(a) * r0} x2={540 + Math.cos(a) * 1500} y2={900 + Math.sin(a) * 1500} stroke="#FFFFFF" strokeWidth={6 + (k % 3) * 4} />
                );
              })}
            </g>
          );
        case 'throwObj': {
          const st = (e.at ?? 0) * fps;
          const p = interpolate(f, [st, st + (e.dur ?? 0.8) * fps], [0, 1], clamp);
          if (f < st || p >= 1) return null;
          const x = e.from[0] + (e.to[0] - e.from[0]) * p;
          const y = e.from[1] + (e.to[1] - e.from[1]) * p - Math.sin(Math.PI * p) * 420;
          return (
            <g key={i} transform={`translate(${x} ${y}) rotate(${p * 900})`}>
              <rect x={-26} y={-44} width={52} height={88} rx={10} fill="#1D1F2B" stroke={INK} strokeWidth={6} />
              <rect x={-18} y={-34} width={36} height={62} rx={4} fill="#7FD3FF" />
            </g>
          );
        }
        case 'glow':
          return (
            <g key={i}>
              <defs>
                <radialGradient id={`glow${i}`}>
                  <stop offset="0" stopColor="rgba(255,240,170,0.9)" />
                  <stop offset="1" stopColor="rgba(255,212,0,0)" />
                </radialGradient>
              </defs>
              <circle cx={e.x} cy={e.y} r={(e.r ?? 260) * (1 + Math.sin(f / 4) * 0.05)} fill={`url(#glow${i})`} />
            </g>
          );
        case 'comet': {
          if (e.inside) {
            return (
              <g key={i}>
                <defs>
                  <linearGradient id={`haze${i}`} x1="0" y1="0" x2="1" y2="1">
                    <stop offset="0" stopColor="rgba(120,255,220,0.42)" />
                    <stop offset="0.5" stopColor="rgba(90,170,255,0.22)" />
                    <stop offset="1" stopColor="rgba(120,255,220,0)" />
                  </linearGradient>
                </defs>
                <rect width={W} height={H} fill={`url(#haze${i})`} opacity={0.75 + 0.25 * Math.sin(f / 9)} />
                {Array.from({ length: 26 }).map((_, k) => (
                  <line key={k} x1={(rnd(k + 40) * 1.6 - 0.3) * W + f * 2} y1={rnd(k + 70) * H * 0.6 - 200} x2={(rnd(k + 40) * 1.6 - 0.3) * W + f * 2 + 420} y2={rnd(k + 70) * H * 0.6 + 120} stroke="#CFFFF1" strokeWidth={3} opacity={0.25} strokeLinecap="round" />
                ))}
              </g>
            );
          }
          const cx = e.x ?? 760;
          const cy = e.y ?? 420;
          const ang = e.angle ?? 205;
          const len = (e.length ?? 900) * (1 + Math.sin(f / 14) * 0.02);
          const sz = e.size ?? 1;
          return (
            <g key={i} transform={`translate(${cx} ${cy}) rotate(${ang})`}>
              <defs>
                <linearGradient id={`ion${i}`} x1="0" y1="0" x2="1" y2="0">
                  <stop offset="0" stopColor="rgba(140,220,255,0.95)" />
                  <stop offset="1" stopColor="rgba(140,220,255,0)" />
                </linearGradient>
                <linearGradient id={`dust${i}`} x1="0" y1="0" x2="1" y2="0">
                  <stop offset="0" stopColor="rgba(255,244,200,0.9)" />
                  <stop offset="1" stopColor="rgba(255,244,200,0)" />
                </linearGradient>
                <radialGradient id={`coma${i}`}>
                  <stop offset="0" stopColor="#FFFFFF" />
                  <stop offset="0.4" stopColor="rgba(200,255,250,0.9)" />
                  <stop offset="1" stopColor="rgba(140,220,255,0)" />
                </radialGradient>
              </defs>
              <path d={`M 0 ${-34 * sz} L ${len} ${-110 * sz} L ${len} ${110 * sz} L 0 ${34 * sz} Z`} fill={`url(#dust${i})`} transform="rotate(-7)" />
              <path d={`M 0 ${-18 * sz} L ${len * 1.15} ${-40 * sz} L ${len * 1.15} ${40 * sz} L 0 ${18 * sz} Z`} fill={`url(#ion${i})`} />
              <circle r={90 * sz * (1 + Math.sin(f / 6) * 0.05)} fill={`url(#coma${i})`} />
              <circle r={22 * sz} fill="#FFFFFF" />
            </g>
          );
        }
        case 'clouds': {
          const base = e.y ?? 700;
          const col = e.color ?? '#3A4166';
          return (
            <g key={i}>
              <rect x={0} y={0} width={W} height={base - 120} fill={col} opacity={0.92} />
              {Array.from({ length: 9 }).map((_, k) => (
                <circle key={k} cx={((k * 160 + f * 1.2) % (W + 320)) - 160} cy={base - 120 + rnd(k + 5) * 60} r={130 + rnd(k + 9) * 70} fill={col} opacity={0.97} />
              ))}
            </g>
          );
        }
        case 'tank': {
          const sc = e.scale ?? 1;
          const cx = e.x ?? 540;
          const bw = 620 * sc;
          const bh = 820 * sc;
          const top = FLOOR_Y - bh;
          const bul = (e.bulge ?? 0) * (1 + 0.25 * Math.sin(f / 2.2));
          const sx = 1 + bul * 0.06;
          const jit = (e.bulge ?? 0) > 0.5 ? Math.sin(f * 1.7) * 4 * (e.bulge ?? 0) : 0;
          const steel = '#9AA5B4';
          const seams = [0.2, 0.4, 0.6, 0.8];
          return (
            <g key={i} transform={`translate(${cx + jit} 0)`}>
              <ellipse cx={0} cy={FLOOR_Y + 6} rx={bw * 0.62} ry={34 * sc} fill="rgba(0,0,0,0.3)" />
              <g transform={`translate(0 ${FLOOR_Y}) scale(${sx} 1) translate(0 ${-FLOOR_Y})`}>
                <path d={`M ${-bw / 2} ${top} L ${-bw / 2} ${FLOOR_Y} L ${bw / 2} ${FLOOR_Y} L ${bw / 2} ${top} Z`} fill={e.wood ? '#A0652E' : steel} stroke={INK} strokeWidth={9} />
                <rect x={-bw / 2} y={top} width={bw * 0.18} height={bh} fill="#FFFFFF" opacity={0.18} />
                <rect x={bw * 0.28} y={top} width={bw * 0.22} height={bh} fill="#000000" opacity={0.14} />
                {e.wood && Array.from({ length: 9 }).map((_, k) => (
                  <line key={`st${k}`} x1={-bw / 2 + (k + 1) * (bw / 10)} y1={top} x2={-bw / 2 + (k + 1) * (bw / 10)} y2={FLOOR_Y} stroke="#6B3E18" strokeWidth={4} />
                ))}
                {e.wood && seams.map((k, j) => {
                  const slipped = e.slip && j === 1;
                  const y = top + bh * k + (slipped ? bh * 0.09 : 0);
                  const tilt = slipped ? 34 * sc * (1 + 0.15 * Math.sin(f / 3)) : 0;
                  return <path key={`h${k}`} d={`M ${-bw / 2 - 8} ${y - tilt} L ${bw / 2 + 8} ${y + tilt}`} stroke="#3A3F47" strokeWidth={22 * sc} strokeLinecap="round" />;
                })}
                {!e.wood && seams.map((k) => (
                  <g key={k}>
                    <line x1={-bw / 2} y1={top + bh * k} x2={bw / 2} y2={top + bh * k} stroke={INK} strokeWidth={5} />
                    {Array.from({ length: 12 }).map((_, r) => (
                      <circle key={r} cx={-bw / 2 + (r + 0.5) * (bw / 12)} cy={top + bh * k - 12} r={5 * sc} fill="#5E6876" />
                    ))}
                  </g>
                ))}
                {e.streaks &&
                  [-0.32, -0.12, 0.05, 0.22, 0.36].map((k, j) => {
                    const y0 = top + bh * seams[j % 4];
                    const len = (120 + rnd(j + 11) * 220) * sc * (1 + 0.04 * Math.sin(f / 10 + j));
                    return <path key={j} d={`M ${bw * k - 10} ${y0} q 4 ${len * 0.5} 0 ${len} q 10 18 20 0 q -4 ${-len * 0.5} 0 ${-len} Z`} fill="#5A2E0E" opacity={0.9} />;
                  })}
                {e.painted &&
                  [-0.3, -0.05, 0.2].map((k, j) => (
                    <rect key={j} x={bw * k - 40} y={top + bh * (0.15 + j * 0.2)} width={110} height={bh * 0.32} rx={14} fill="#6B4226" opacity={0.95} />
                  ))}
                {/* roof */}
                <path d={`M ${-bw / 2 - 10} ${top} L 0 ${top - 110 * sc} L ${bw / 2 + 10} ${top} Z`} fill={e.wood ? '#7A4A20' : '#7D8896'} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
                {e.label && (
                  <g>
                    <rect x={-bw * 0.36} y={top + bh * 0.05} width={bw * 0.72} height={70 * sc} rx={10} fill="#FFD400" stroke={INK} strokeWidth={6} />
                    <text x={0} y={top + bh * 0.05 + 50 * sc} textAnchor="middle" fontFamily="Anton, Impact, sans-serif" fontSize={46 * sc} fill={INK}>{e.label}</text>
                  </g>
                )}
                {e.burst && (
                  <g>
                    <path d={`M ${bw * 0.05} ${top + bh * 0.25} l -30 90 l 40 60 l -50 110 l 30 80 l -20 140`} stroke={INK} strokeWidth={14} fill="none" strokeLinejoin="round" />
                    {Array.from({ length: 6 }).map((_, j) => {
                      const y = top + bh * (0.35 + j * 0.1);
                      const reach = interpolate(f, [0, 18], [0, 380 + j * 40], clamp) * sc;
                      return <path key={j} d={`M ${bw * 0.05} ${y} q ${reach * 0.6} ${-60 + j * 6} ${reach} ${120 + j * 30}`} stroke={e.fluid ?? '#4A230A'} strokeWidth={(46 - j * 3) * sc} fill="none" strokeLinecap="round" />;
                    })}
                  </g>
                )}
              </g>
            </g>
          );
        }
        case 'flood': {
          const col = e.color ?? '#4A230A';
          const lvl = e.level ?? 1500;
          const r = e.rise ? interpolate(f, [0, e.rise * fps], [H, lvl], { ...clamp, easing: Easing.out(Easing.cubic) }) : lvl;
          const wav = (x: number) => Math.sin(x / 90 + f / 6) * 14 + Math.sin(x / 37 - f / 4) * 6;
          let d = `M 0 ${H} L 0 ${r + wav(0)}`;
          for (let x = 0; x <= W; x += 40) d += ` L ${x} ${r + wav(x)}`;
          d += ` L ${W} ${H} Z`;
          const wx = e.wave ? interpolate(f, [0, 1.6 * fps], [-700, W + 300], { ...clamp, easing: Easing.in(Easing.quad) }) : 0;
          return (
            <g key={i}>
              <path d={d} fill={col} stroke={INK} strokeWidth={7} />
              {e.foam && Array.from({ length: 16 }).map((_, k) => (
                <circle key={`fo${k}`} cx={k * 72 + 20} cy={r + wav(k * 72 + 20) + 6} r={34 + rnd(k + 41) * 22} fill="#F4E9D8" stroke={INK} strokeWidth={4} />
              ))}
              {Array.from({ length: 7 }).map((_, k) => (
                <ellipse key={k} cx={((k * 173 + f * 2) % (W + 100)) - 50} cy={r + 60 + (k % 3) * 70} rx={60} ry={10} fill="#8A4A1C" opacity={0.6} />
              ))}
              {e.wave && (
                <g transform={`translate(${wx} 0)`}>
                  <path d={`M -900 ${H} L -900 ${r - 40} C -500 ${r - 60}, -250 ${r - 700}, 0 ${r - 760} C 160 ${r - 790}, 300 ${r - 640}, 230 ${r - 520} C 160 ${r - 420}, 60 ${r - 560}, 110 ${r - 300} L 200 ${H} Z`} fill={col} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
                  {e.foam && <path d={`M -500 ${r - 300} C -250 ${r - 650}, 0 ${r - 790}, 150 ${r - 700} C 260 ${r - 630}, 250 ${r - 520}, 190 ${r - 480}`} stroke="#F4E9D8" strokeWidth={60} fill="none" strokeLinecap="round" />}
                  <path d={`M -300 ${r - 560} C -150 ${r - 700}, 60 ${r - 740}, 160 ${r - 640}`} stroke="#8A4A1C" strokeWidth={20} fill="none" strokeLinecap="round" opacity={0.8} />
                </g>
              )}
            </g>
          );
        }
        case 'forest': {
          const base = e.y ?? FLOOR_Y;
          const cxf = e.center ?? 540;
          const green = e.burnt ? '#3B3A2E' : '#2E7D3A';
          const dark = e.burnt ? '#24231C' : '#1F5A29';
          const trunk = e.burnt ? '#2A1E14' : '#6B4426';
          return (
            <g key={i}>
              {Array.from({ length: 14 }).map((_, k) => {
                const x = -40 + k * 85 + rnd(k + 3) * 30;
                const h = 260 + rnd(k + 17) * 140;
                const near = Math.abs(x - cxf) < (e.poles ?? 0);
                if (e.fallen && !near) {
                  const dir = x < cxf ? -1 : 1;
                  return (
                    <g key={k} transform={`translate(${x} ${base - 10}) rotate(${dir * (84 + rnd(k) * 8)})`}>
                      <rect x={-9} y={-h} width={18} height={h} fill={trunk} stroke={INK} strokeWidth={4} />
                      {[0.15, 0.35, 0.55].map((q, j) => <line key={j} x1={0} y1={-h * (1 - q)} x2={dir * -30} y2={-h * (1 - q) + 30} stroke={trunk} strokeWidth={6} />)}
                    </g>
                  );
                }
                if (e.fallen && near) {
                  return <rect key={k} x={x - 9} y={base - h} width={18} height={h} fill={trunk} stroke={INK} strokeWidth={4} />;
                }
                const sway = Math.sin(f / 20 + k) * 2;
                return (
                  <g key={k} transform={`translate(${x} ${base}) rotate(${sway})`}>
                    <rect x={-10} y={-60} width={20} height={60} fill={trunk} stroke={INK} strokeWidth={4} />
                    <path d={`M 0 ${-h} L ${-70} ${-60} L 70 -60 Z`} fill={k % 2 ? green : dark} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                    <path d={`M 0 ${-h} L ${-50} ${-h * 0.55} L 50 ${-h * 0.55} Z`} fill={k % 2 ? dark : green} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                  </g>
                );
              })}
            </g>
          );
        }
        case 'dam': {
          const dx = e.x ?? 620;
          const crest = FLOOR_Y - (e.lowered ? 560 : 610);
          const lvl = Math.max(crest - (e.overflow || e.breach ? 14 : -40), e.level ?? crest + 60);
          const water = '#3E7FB0';
          const tw = e.lowered ? 200 : 130;
          const t = e.breach ? interpolate(f, [0, 1.4 * fps], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) }) : 0;
          const lakeTop = lvl + t * 240;
          return (
            <g key={i}>
              <rect x={0} y={lakeTop} width={dx} height={FLOOR_Y - lakeTop + 140} fill={water} stroke={INK} strokeWidth={6} />
              {Array.from({ length: 5 }).map((_, k) => (
                <path key={k} d={`M ${40 + k * 110 + ((f * 1.5) % 40)} ${lakeTop + 40 + (k % 2) * 30} q 20 -10 40 0`} stroke="#9CCAE8" strokeWidth={5} fill="none" />
              ))}
              <path d={`M ${dx - 440} ${FLOOR_Y + 140} L ${dx - tw / 2} ${crest} L ${dx + tw / 2} ${crest} L ${dx + 440} ${FLOOR_Y + 140} Z`} fill="#7A8B4A" stroke={INK} strokeWidth={9} strokeLinejoin="round" />
              <path d={`M ${dx - 440} ${FLOOR_Y + 140} L ${dx - tw / 2} ${crest} L ${dx - tw / 2 + 30} ${crest} L ${dx - 380} ${FLOOR_Y + 140} Z`} fill="#8E7B55" opacity={0.6} />
              {e.lowered && <line x1={dx - tw / 2 + 12} y1={crest - 4} x2={dx + tw / 2 - 12} y2={crest - 4} stroke="#FFD400" strokeWidth={6} strokeDasharray="18 14" />}
              {e.screen && (
                <g>
                  {Array.from({ length: 6 }).map((_, k) => (
                    <line key={k} x1={dx - tw / 2 - 40 + k * 14} y1={crest - 20} x2={dx - tw / 2 - 40 + k * 14} y2={crest + 50} stroke={INK} strokeWidth={5} />
                  ))}
                  {Array.from({ length: 5 }).map((_, k) => (
                    <ellipse key={`d${k}`} cx={dx - tw / 2 - 30 + rnd(k + 3) * 70} cy={crest + 10 + rnd(k + 8) * 30} rx={24} ry={12} fill="#6B4A2A" stroke={INK} strokeWidth={3} transform={`rotate(${rnd(k) * 60 - 30} ${dx - tw / 2} ${crest})`} />
                  ))}
                </g>
              )}
              {e.overflow && !e.breach && (
                <path d={`M ${dx - tw / 2} ${crest - 10} L ${dx + tw / 2} ${crest - 10} Q ${dx + tw / 2 + 120} ${crest + 60 + Math.sin(f / 3) * 6} ${dx + 420} ${FLOOR_Y + 120} L ${dx + 360} ${FLOOR_Y + 120} Q ${dx + tw / 2 + 60} ${crest + 90} ${dx + tw / 2 - 10} ${crest + 14} Z`} fill={water} opacity={0.92} stroke={INK} strokeWidth={5} />
              )}
              {e.breach && (
                <g>
                  <path d={`M ${dx - 200} ${FLOOR_Y + 140} L ${dx - 90} ${crest - 6} L ${dx + 90} ${crest - 6} L ${dx + 200} ${FLOOR_Y + 140} Z`} fill={water} stroke={INK} strokeWidth={7} />
                  <path d={`M ${dx} ${lakeTop} C ${dx + 200} ${lakeTop - 40}, ${dx + 380 + t * 300} ${FLOOR_Y - 220}, ${W + 80} ${FLOOR_Y - 120 + t * 60} L ${W + 80} ${FLOOR_Y + 160} L ${dx} ${FLOOR_Y + 160} Z`} fill={water} stroke={INK} strokeWidth={8} />
                  {Array.from({ length: 8 }).map((_, k) => (
                    <circle key={k} cx={dx + 120 + k * 90 + ((f * 6) % 90)} cy={FLOOR_Y - 170 + Math.sin(k + f / 4) * 30} r={18 + rnd(k + 5) * 16} fill="#DCEFFA" stroke={INK} strokeWidth={3} />
                  ))}
                </g>
              )}
            </g>
          );
        }
        case 'ship': {
          const sc = e.scale ?? 1;
          const sx = e.x ?? 540;
          const wl = e.y ?? FLOOR_Y - 40;
          const hull = e.color ?? '#3A3F47';
          const bob = Math.sin(f / 9) * 4;
          return (
            <g key={i} transform={`translate(${sx} ${wl + bob}) scale(${sc * (e.facing ?? 1)} ${sc})`}>
              {e.fire && Array.from({ length: 7 }).map((_, k) => {
                const t = ((f * 1.4 + k * 26) % 180) / 180;
                return <circle key={`sm${k}`} cx={-60 + Math.sin(k + f / 20) * 30 + t * 120} cy={-200 - t * 620} r={60 + t * 110} fill="#1E1E24" opacity={0.75 * (1 - t * 0.6)} />;
              })}
              <path d="M -330 -90 L 330 -90 L 280 10 L -300 10 Z" fill={hull} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
              <rect x={-330} y={-100} width={660} height={18} fill="#C8102E" stroke={INK} strokeWidth={5} />
              <rect x={120} y={-210} width={150} height={120} rx={8} fill="#F4F4F4" stroke={INK} strokeWidth={8} />
              {[0, 1, 2].map((k) => <rect key={k} x={138 + k * 44} y={-185} width={28} height={24} rx={4} fill="#8EC5FF" stroke={INK} strokeWidth={4} />)}
              <rect x={170} y={-290} width={44} height={82} fill="#2A2A30" stroke={INK} strokeWidth={7} />
              <rect x={-250} y={-150} width={110} height={60} fill="#B5651D" stroke={INK} strokeWidth={6} />
              <rect x={-130} y={-150} width={110} height={60} fill="#2F7BFF" stroke={INK} strokeWidth={6} />
              <rect x={-10} y={-150} width={110} height={60} fill="#B5651D" stroke={INK} strokeWidth={6} />
              {e.label && <text x={-20} y={-30} textAnchor="middle" fontFamily="Anton, Impact, sans-serif" fontSize={56} fill="#FFFFFF">{e.label}</text>}
              {e.fire && Array.from({ length: 6 }).map((_, k) => {
                const h = 90 + Math.sin(f / 2 + k * 1.7) * 30 + rnd(k + 2) * 60;
                const x0 = -240 + k * 60;
                return <path key={`fl${k}`} d={`M ${x0} -150 Q ${x0 - 30} ${-150 - h * 0.5} ${x0 + 10} ${-150 - h} Q ${x0 + 40} ${-150 - h * 0.5} ${x0 + 30} -150 Z`} fill={k % 2 ? '#FF8A3D' : '#FFD400'} stroke={INK} strokeWidth={4} />;
              })}
            </g>
          );
        }
        case 'wildfire': {
          const gy = e.y ?? FLOOR_Y;
          const fh = e.h ?? 320;
          const reach = (e.front ?? 1) * (W + 120);
          const n = 18;
          return (
            <g key={i}>
              <rect width={W} height={gy} fill="#FF6A00" opacity={0.18} />
              {Array.from({ length: n }).map((_, k) => {
                const x0 = -60 + k * ((W + 120) / n);
                if (x0 > reach) return null;
                const h = fh * (0.6 + rnd(k + 3) * 0.6) * (1 + 0.18 * Math.sin(f / 3 + k * 1.3));
                const w = (W + 120) / n * 1.6;
                return (
                  <g key={k}>
                    <path d={`M ${x0 - w / 2} ${gy} Q ${x0 - w * 0.4} ${gy - h * 0.55} ${x0 + Math.sin(f / 4 + k) * 20} ${gy - h} Q ${x0 + w * 0.4} ${gy - h * 0.55} ${x0 + w / 2} ${gy} Z`} fill="#FF4A1A" stroke={INK} strokeWidth={5} />
                    <path d={`M ${x0 - w / 4} ${gy} Q ${x0 - w * 0.2} ${gy - h * 0.35} ${x0} ${gy - h * 0.62} Q ${x0 + w * 0.2} ${gy - h * 0.35} ${x0 + w / 4} ${gy} Z`} fill="#FFD400" />
                  </g>
                );
              })}
              {e.whirl !== undefined && (
                <g>
                  {Array.from({ length: 9 }).map((_, k) => {
                    const yy = gy - k * 95;
                    const rw = 70 + k * 26;
                    const ph = f / 2.2 + k * 0.9;
                    return <ellipse key={`w${k}`} cx={e.whirl! + Math.sin(ph) * (20 + k * 6)} cy={yy} rx={rw} ry={34} fill="none" stroke={k % 2 ? '#FFD400' : '#FF4A1A'} strokeWidth={22} opacity={0.9} />;
                  })}
                </g>
              )}
              {(e.embers ?? true) && Array.from({ length: 26 }).map((_, k) => {
                const t = ((f * (1.2 + rnd(k) * 1.5) + k * 37) % 300) / 300;
                return <circle key={`em${k}`} cx={(rnd(k + 9) * W + Math.sin(f / 10 + k) * 40 + t * 200) % W} cy={gy - t * gy * 0.9} r={4 + rnd(k + 1) * 5} fill={k % 3 ? '#FFB020' : '#FF4A1A'} opacity={1 - t} />;
              })}
            </g>
          );
        }
        case 'emus': {
          const n = e.count ?? 9;
          const dir = e.dir ?? 1;
          const sp = e.speed ?? 9;
          const gy = e.y ?? FLOOR_Y;
          const sc = e.scale ?? 1;
          const span = W + 600;
          return (
            <g key={i}>
              {Array.from({ length: n }).map((_, k) => {
                const s2 = sc * (0.75 + rnd(k + 4) * 0.5);
                const base = rnd(k + 21) * span;
                const x = ((base + f * sp * (0.8 + rnd(k) * 0.5)) % span) - 300;
                const xx = dir > 0 ? x : W - x;
                const yy = gy - rnd(k + 7) * 120 * sc;
                const step = Math.sin(f / 2 + k * 1.7);
                return (
                  <g key={k} transform={`translate(${xx} ${yy}) scale(${s2 * dir} ${s2})`}>
                    <line x1={-12} y1={-70} x2={-12 - step * 26} y2={0} stroke="#3A3A3A" strokeWidth={9} strokeLinecap="round" />
                    <line x1={14} y1={-70} x2={14 + step * 26} y2={0} stroke="#3A3A3A" strokeWidth={9} strokeLinecap="round" />
                    <ellipse cx={0} cy={-110} rx={70} ry={52} fill="#5B4A3A" stroke={INK} strokeWidth={6} />
                    <path d={`M 40 -130 Q 62 -${190 + step * 6} 58 -230`} stroke="#6E8CA0" strokeWidth={16} fill="none" strokeLinecap="round" />
                    <ellipse cx={66} cy={-236} rx={20} ry={15} fill="#6E8CA0" stroke={INK} strokeWidth={5} />
                    <path d="M 84 -236 L 104 -232 L 84 -228 Z" fill="#2A2A2A" />
                    <circle cx={70} cy={-240} r={4} fill={INK} />
                  </g>
                );
              })}
            </g>
          );
        }
        case 'drone': {
          const sc = e.scale ?? 1;
          const dx = (e.x ?? 540) + Math.sin(f / 11 + (e.x ?? 0)) * 30;
          const dy = (e.y ?? 420) + Math.sin(f / 7 + (e.x ?? 0)) * 14;
          const spin = (f * 40) % 360;
          return (
            <g key={i} transform={`translate(${dx} ${dy}) scale(${sc})`}>
              {[-110, 110].map((ox) => (
                <g key={ox}>
                  <line x1={0} y1={0} x2={ox} y2={-18} stroke={INK} strokeWidth={10} />
                  <rect x={ox - 6} y={-40} width={12} height={24} fill={INK} />
                  <ellipse cx={ox} cy={-42} rx={70 * Math.abs(Math.cos((spin * Math.PI) / 180)) + 10} ry={8} fill="#C9D3DC" stroke={INK} strokeWidth={4} opacity={0.9} />
                </g>
              ))}
              <rect x={-60} y={-24} width={120} height={50} rx={16} fill="#E8ECF0" stroke={INK} strokeWidth={7} />
              <circle cx={0} cy={36} r={16} fill="#2A2F3A" stroke={INK} strokeWidth={5} />
              <circle cx={40} cy={-6} r={7} fill={Math.floor(f / 8) % 2 ? '#FF4A3D' : '#5A1E1E'} />
            </g>
          );
        }
        case 'whirlpool': {
          const wx = e.x ?? 540;
          const top = (e.level ?? 1150) + (e.drain ?? 0) * 320;
          const water = '#3E7FB0';
          const rot = f * 4;
          return (
            <g key={i}>
              <rect x={0} y={top} width={W} height={H - top} fill={water} stroke={INK} strokeWidth={6} />
              {Array.from({ length: 9 }).map((_, k) => {
                const rx = 520 - k * 54;
                const ry = 120 - k * 12;
                return <ellipse key={k} cx={wx} cy={top + 110 + k * 26} rx={rx} ry={ry} fill={k === 8 ? '#0E2238' : k > 4 ? '#24527A' : 'none'} stroke={k % 2 ? '#CFE6F5' : '#1E4568'} strokeWidth={16 - k} strokeDasharray="70 36" style={{ strokeDashoffset: (rot * (k + 1)) % 1000 }} />;
              })}
              <ellipse cx={wx} cy={top + 330} rx={80} ry={30} fill="#06121F" />
              {Array.from({ length: e.barges ?? 0 }).map((_, k) => {
                const a = (rot * (1 + k * 0.2) + k * 70) * Math.PI / 180;
                const rr = 340 - ((f * 1.2 + k * 60) % 260);
                const bx = wx + Math.cos(a) * rr;
                const by = top + 160 + Math.sin(a) * rr * 0.2;
                return <rect key={`b${k}`} x={bx - 50} y={by - 22} width={100} height={36} rx={6} fill={k % 2 ? '#B5651D' : '#8A3A2A'} stroke={INK} strokeWidth={5} transform={`rotate(${Math.sin(a) * 20} ${bx} ${by})`} />;
              })}
              {e.fall && (
                <g>
                  <rect x={0} y={top - 260} width={150} height={260} fill="#6FA8D0" stroke={INK} strokeWidth={6} />
                  {Array.from({ length: 6 }).map((_, k) => (
                    <line key={`f${k}`} x1={20 + k * 22} y1={top - 260 + ((f * 9 + k * 40) % 240)} x2={20 + k * 22} y2={top - 220 + ((f * 9 + k * 40) % 240)} stroke="#DCEFFA" strokeWidth={6} />
                  ))}
                </g>
              )}
            </g>
          );
        }
        case 'vents': {
          const gy = e.y ?? FLOOR_Y;
          const n = e.count ?? 6;
          const xs = Array.from({ length: n }).map((_, k) => 90 + (k + 0.5) * ((W - 180) / n) + (rnd(k + 41) - 0.5) * 80);
          const hx = e.hole;
          const hw = e.holeW ?? 150;
          return (
            <g key={i}>
              {e.dead && [120, 330, 760, 980].map((tx, k) => (
                <g key={`t${k}`} stroke="#5E5A55" strokeLinecap="round" fill="none">
                  <line x1={tx} y1={gy} x2={tx} y2={gy - 360 - k * 30} strokeWidth={22} />
                  <line x1={tx} y1={gy - 220} x2={tx - 70} y2={gy - 300} strokeWidth={12} />
                  <line x1={tx} y1={gy - 280} x2={tx + 80} y2={gy - 370} strokeWidth={12} />
                </g>
              ))}
              {xs.map((x, k) => {
                const pts = Array.from({ length: 6 }).map((_, j) => `${x - 90 + j * 36},${gy + 10 + (j % 2 ? 26 : 4) + rnd(k * 7 + j) * 10}`).join(' ');
                return (
                  <g key={`c${k}`}>
                    <polyline points={pts} fill="none" stroke={INK} strokeWidth={9} strokeLinejoin="round" />
                    {e.glow && <ellipse cx={x} cy={gy + 20} rx={120} ry={34} fill="#FF6A2A" opacity={0.28 + 0.12 * Math.sin(f / 5 + k)} />}
                    {e.glow && <polyline points={pts} fill="none" stroke="#FFB03D" strokeWidth={6} opacity={0.7 + 0.3 * Math.sin(f / 5 + k)} />}
                  </g>
                );
              })}
              {hx !== undefined && (
                <g>
                  <ellipse cx={hx} cy={gy + 30} rx={hw} ry={hw * 0.32} fill="#120C0A" stroke={INK} strokeWidth={8} />
                  <ellipse cx={hx} cy={gy + 36} rx={hw * 0.6} ry={hw * 0.16} fill="#FF6A2A" opacity={0.45 + 0.25 * Math.sin(f / 4)} />
                </g>
              )}
              {[...xs.map((x) => ({ x, big: false })), ...(hx !== undefined ? [{ x: hx, big: true }] : [])].map(({ x, big }, k) =>
                Array.from({ length: big ? 9 : 5 }).map((_, j) => {
                  const life = 70;
                  const ph = ((f + j * (life / (big ? 9 : 5)) + k * 13) % life) / life;
                  const sz = (big ? 130 : 80) * (0.5 + ph * 1.6);
                  return (
                    <circle key={`s${k}-${j}`} cx={x + Math.sin(ph * 6 + k + j) * 30 + ph * 60} cy={gy - ph * (big ? 900 : 620)} r={sz}
                      fill="#D9D4CC" stroke="#A9A39A" strokeWidth={4} opacity={(1 - ph) * (big ? 0.8 : 0.7)} />
                  );
                }),
              )}
            </g>
          );
        }
        case 'underground': {
          const gy = e.y ?? FLOOR_Y - 300;
          const sp = e.grow ? interpolate(f, [0, e.grow * fps], [0, e.spread ?? 1], clamp) : (e.spread ?? 1);
          const seams = [gy + 140, gy + 330];
          return (
            <g key={i}>
              <rect x={0} y={gy} width={W} height={H - gy} fill="#6B4A2F" />
              <rect x={0} y={gy} width={W} height={26} fill="#4E8A3A" stroke={INK} strokeWidth={6} />
              {Array.from({ length: 22 }).map((_, k) => (
                <circle key={`p${k}`} cx={rnd(k + 5) * W} cy={gy + 60 + rnd(k + 9) * (H - gy - 80)} r={6 + rnd(k) * 10} fill="#57391F" />
              ))}
              {seams.map((sy, k) => (
                <g key={`s${k}`}>
                  <rect x={0} y={sy - 50} width={W} height={100} fill="#1E1A1A" />
                  {Array.from({ length: 5 }).map((_, j) => (
                    <rect key={j} x={30 + j * 210 + k * 60} y={sy - 34} width={150} height={68} rx={10} fill="#0B0909" stroke="#3A3330" strokeWidth={4} />
                  ))}
                  {Array.from({ length: 14 }).map((_, j) => {
                    const fx_ = 20 + j * 76;
                    if (fx_ > sp * W) return null;
                    const fl = 46 + Math.sin(f / 3 + j * 1.7 + k) * 14;
                    return (
                      <g key={`f${j}`}>
                        <path d={`M ${fx_ - 30} ${sy + 34} Q ${fx_} ${sy + 34 - fl * 2} ${fx_ + 30} ${sy + 34} Z`} fill="#FF6A2A" />
                        <path d={`M ${fx_ - 16} ${sy + 34} Q ${fx_} ${sy + 34 - fl * 1.1} ${fx_ + 16} ${sy + 34} Z`} fill="#FFD400" />
                      </g>
                    );
                  })}
                </g>
              ))}
              <rect x={0} y={gy} width={W} height={H - gy} fill="none" stroke={INK} strokeWidth={6} />
            </g>
          );
        }
        case 'smog': {
          const col = e.color ?? '#9A8A5C';
          const dn = (e.density ?? 0.6) * (e.thicken ? interpolate(f, [0, e.thicken * fps], [0.15, 1], clamp) : 1);
          return (
            <g key={i}>
              <defs>
                <radialGradient id={`lamp${i}`}>
                  <stop offset="0" stopColor="rgba(255,226,140,0.95)" />
                  <stop offset="0.25" stopColor="rgba(255,210,110,0.55)" />
                  <stop offset="1" stopColor="rgba(255,200,100,0)" />
                </radialGradient>
              </defs>
              <rect width={W} height={H} fill={col} opacity={Math.min(0.9, dn * 1.05)} />
              {Array.from({ length: 12 }).map((_, k) => (
                <ellipse key={k} cx={((k * 210 + f * (0.6 + rnd(k + 3) * 0.9)) % (W + 600)) - 300}
                  cy={150 + rnd(k + 11) * (H - 300)} rx={260 + rnd(k + 7) * 220} ry={120 + rnd(k + 2) * 90}
                  fill={col} opacity={Math.min(0.9, dn * (0.35 + rnd(k + 17) * 0.3))} />
              ))}
              {(e.lamps ?? []).map(([lx, ly], k) => (
                <circle key={`l${k}`} cx={lx} cy={ly} r={150 * (1 + Math.sin(f / 6 + k) * 0.04)} fill={`url(#lamp${i})`} />
              ))}
            </g>
          );
        }
        case 'vignette':
          return (
            <g key={i}>
              <defs>
                <radialGradient id="vig">
                  <stop offset="0.55" stopColor="rgba(0,0,0,0)" />
                  <stop offset="1" stopColor={e.color ?? 'rgba(0,0,0,0.7)'} />
                </radialGradient>
              </defs>
              <rect width={W} height={H} fill="url(#vig)" />
            </g>
          );
      }
      return null;
    })}
  </g>
);
