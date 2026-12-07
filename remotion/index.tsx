import {AbsoluteFill, Composition, Img, interpolate, registerRoot, staticFile, useCurrentFrame} from 'remotion';
import {ScanlineOverlay} from '../vfx/overlays/ScanlineOverlay';

const PipelineTest = () => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 47], [1, 1.12]);
  return (
    <AbsoluteFill style={{backgroundColor: '#151b25', overflow: 'hidden'}}>
      <Img src={staticFile('pipeline-source.png')} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${scale})`}} />
      <ScanlineOverlay />
      <div style={{position: 'absolute', bottom: 28, left: 30, color: '#fff', font: 'bold 24px sans-serif'}}>SAINTS STUDIOS</div>
    </AbsoluteFill>
  );
};

registerRoot(() => <Composition id="PipelineTest" component={PipelineTest} width={640} height={360} fps={24} durationInFrames={48} />);
