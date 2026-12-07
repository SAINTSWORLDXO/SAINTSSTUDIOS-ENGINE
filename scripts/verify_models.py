from pathlib import Path
import sys

import cv2
import librosa
import numpy as np
import soundfile as sf
import torch
import whisper
from sam2.build_sam import build_sam2
from sam2.sam2_image_predictor import SAM2ImagePredictor

root = Path(__file__).resolve().parents[1]
models = root / '.runtime/models'
renders = root / 'renders'
sys.path.insert(0, str(root / '.runtime/depth-anything-v2'))
from depth_anything_v2.dpt import DepthAnythingV2

device = 'mps' if torch.backends.mps.is_available() else 'cpu'
assert torch.arange(4, device=device).sum().item() == 6
print(f'PyTorch {torch.__version__} tensor execution on {device}', flush=True)

source = cv2.imread(str(root / 'public/pipeline-source.png'))
assert source is not None
rgb = cv2.cvtColor(source, cv2.COLOR_BGR2RGB)
print(f'OpenCV {cv2.__version__} decoded {rgb.shape}', flush=True)

sam = SAM2ImagePredictor(build_sam2('configs/sam2.1/sam2.1_hiera_t.yaml',
    str(models / 'sam2.1_hiera_tiny.pt'), device=device))
with torch.inference_mode():
    sam.set_image(rgb)
    masks, scores, _ = sam.predict(point_coords=np.array([[320, 180]]),
                                  point_labels=np.array([1]))
assert len(masks) == len(scores) and np.isfinite(scores).all()
assert cv2.imwrite(str(renders / 'sam2-mask.png'), masks[scores.argmax()].astype(np.uint8) * 255)
print('SAM 2.1 Tiny produced a segmentation mask', flush=True)
del sam

depth = DepthAnythingV2(encoder='vits', features=64, out_channels=[48, 96, 192, 384])
depth.load_state_dict(torch.load(models / 'depth_anything_v2_vits.pth', map_location='cpu', weights_only=True))
depth = depth.to(device).eval()
relative_depth = depth.infer_image(source, input_size=392)
assert relative_depth.shape == source.shape[:2] and np.isfinite(relative_depth).all()
depth_png = cv2.normalize(relative_depth, None, 0, 65535, cv2.NORM_MINMAX).astype(np.uint16)
assert cv2.imwrite(str(renders / 'relative-depth.png'), depth_png)
print('Depth Anything V2 Small produced a 16-bit relative depth map', flush=True)
del depth

audio, rate = sf.read(renders / 'speech-test.wav')
resampled = librosa.resample(audio, orig_sr=rate, target_sr=16_000)
rms = float(librosa.feature.rms(y=resampled).mean())
assert rms > 0
print(f'librosa {librosa.__version__} decoded and measured speech, RMS={rms:.4f}', flush=True)

model = whisper.load_model('base.en', device='cpu', download_root=str(models / 'whisper'))
result = model.transcribe(resampled.astype(np.float32), language='en', fp16=False)
transcript = result['text'].strip()
assert 'country' in transcript.lower(), transcript
(renders / 'speech-test.txt').write_text(transcript + '\n')
print(f'Whisper base.en transcript: {transcript}', flush=True)
