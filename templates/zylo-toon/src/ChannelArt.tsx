import React from 'react';
import { AbsoluteFill } from 'remotion';
import { brand } from '../../zylo-shared/brand';
import { Bit, Human, INK, LOOKS } from '../../zylo-shared/toon/Character';

/** Sunburst rays from (cx, cy). */
const Rays: React.FC<{ w: number; h: number; cx: number; cy: number; n?: number; color?: string; opacity?: number }> = ({ w, h, cx, cy, n = 28, color = brand.accent, opacity = 0.07 }) => {
  const r = Math.hypot(w, h);
  return (
    <g opacity={opacity}>
      {Array.from({ length: n }).map((_, k) => {
        const a0 = (k / n) * Math.PI * 2;
        const a1 = a0 + Math.PI / n;
        return <path key={k} d={`M ${cx} ${cy} L ${cx + Math.cos(a0) * r} ${cy + Math.sin(a0) * r} L ${cx + Math.cos(a1) * r} ${cy + Math.sin(a1) * r} Z`} fill={color} />;
      })}
    </g>
  );
};

/** YouTube channel banner, 2560x1440. Everything that matters sits in the 1546x423 safe area (x 507..2053, y 508..931). */
export const ChannelBanner: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: brand.bg }}>
    <svg viewBox="0 0 2560 1440" width="100%" height="100%">
      <Rays w={2560} h={1440} cx={1280} cy={720} opacity={0.08} />
      {/* faint safe-area glow */}
      <ellipse cx={1280} cy={720} rx={900} ry={330} fill={brand.accent} opacity={0.05} />
      {/* Bit on the left of the safe area */}
      <g transform="translate(700 1000) scale(0.9) translate(-150 -600)">
        <Bit expr="happy" talk={0} t={0} />
      </g>
      {/* Jay on the right */}
      <g transform="translate(1860 922) scale(0.66 0.66) translate(-150 -600)">
        <Human look={LOOKS.hero} pose="cheer" expr="grin" talk={0} t={0} seed={1} />
      </g>
    </svg>
    <div style={{ position: 'absolute', left: 860, top: 515, width: 840, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
      <div style={{ fontFamily: brand.display, fontSize: 250, lineHeight: 0.95, color: brand.text, WebkitTextStroke: `6px ${INK}`, textShadow: `10px 10px 0 ${INK}`, letterSpacing: 4 }}>zylo</div>
      <div style={{ fontFamily: brand.display, fontSize: 78, lineHeight: 1, color: brand.bg, background: brand.accent, padding: '10px 26px 2px', transform: 'rotate(-2deg)', marginTop: 6, textTransform: 'uppercase' }}>What if...?</div>
      <div style={{ fontFamily: brand.display, fontSize: 46, color: brand.text, marginTop: 22, textTransform: 'uppercase', letterSpacing: 2, textShadow: `4px 4px 0 ${INK}` }}>Real history. Animated.</div>
    </div>
  </AbsoluteFill>
);

/** YouTube profile picture, 800x800 (shown as a circle): Bit on brand yellow. */
export const ChannelAvatar: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: brand.accent }}>
    <svg viewBox="0 0 800 800" width="100%" height="100%">
      <Rays w={800} h={800} cx={400} cy={400} n={20} color="#FFFFFF" opacity={0.25} />
      <g transform="translate(400 1170) scale(1.65) translate(-150 -600)">
        <Bit expr="happy" talk={0} t={0} />
      </g>
    </svg>
  </AbsoluteFill>
);
