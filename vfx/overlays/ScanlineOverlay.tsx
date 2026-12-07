import {AbsoluteFill} from 'remotion';

export const ScanlineOverlay = ({opacity = 0.24, spacing = 8}) => (
  <AbsoluteFill
    style={{
      opacity,
      pointerEvents: 'none',
      backgroundImage: `repeating-linear-gradient(transparent 0 ${spacing - 1}px, #000 ${spacing - 1}px ${spacing}px)`,
    }}
  />
);
