# SAINTS Studios Engine software inventory

Verified December 6, 2026 on a MacBook Pro (Mac15,9) with Apple M3 Max (16 CPU cores, 40 GPU cores), 64 GB unified memory and macOS 26.6.2. The main volume reported 69 GiB free before setup.

| Tool | Installed version or revision | Verification |
| --- | --- | --- |
| Apple Git | 2.54.0 | Initialized local main branch. Use scripts/git-engine because the sandbox denied the root .git entry. |
| Homebrew | Pending | The official installer could not use sudo for /opt/homebrew. |
| FFmpeg | 9.0 ARM64 | Encoded and fully decoded a 960×180 H.264/AAC MP4 containing source, mask and depth. |
| Python / uv | 3.12.16 / 0.13.13 | Executed project verification scripts. Dependencies passed uv pip check. |
| Node.js / npm | 24.23.0 / 11.21.3 | Official ARM64 archive verified by checksum. Installed the locked Remotion packages. |
| OpenCV | 5.1.0 headless | Decoded source PNG and wrote model outputs. |
| PyTorch | 2.15.0 | Executed CPU tensor math and inference. The sandbox reported no accessible Metal device. |
| Blender | 4.5.9 LTS ARM64 | Installed from the checksum-verified official DMG and ran --version. Headless render crashed during Metal initialization. |
| Remotion | 4.0.548 | Rendered and decoded 48 frames at 640×360 and 24 fps. Used a single-process Chromium launcher in this session. npm audit reported 0 vulnerabilities after the ws override. |
| ComfyUI | 237920d | Ran a CPU localhost server and executed an EmptyImage → SaveImage graph. Diffusion generation was outside this test. |
| SAM 2.1 Tiny | 2b90b9f source | Predicted a mask and saved it as PNG. Compact starter checkpoint for local segmentation. |
| Depth Anything V2 Small | a561b84 source | Ran ViT-S inference and wrote a 16-bit relative depth map. Chosen for compact size and its Apache-2.0 license. |
| Whisper / librosa / SoundFile | 20250625 / 1.0.1 / 0.14.0 | Whisper base.en transcribed the sample on CPU. Audio libraries decoded, resampled and measured it. |
| GitHub CLI | 2.106.1 | CLI starts. Authentication is required before the private SAINTS-ENGINE remote can be created. |

## Model sources and license references

- [SAM 2.1 Tiny](https://github.com/facebookresearch/sam2)
- [Depth Anything V2 Small](https://github.com/DepthAnything/Depth-Anything-V2)
- [Whisper base.en](https://github.com/openai/whisper)
- [Speech test fixture](https://github.com/ggml-org/whisper.cpp/blob/master/samples/jfk.wav)
- [Remotion free-license eligibility](https://www.remotion.dev/docs/license/faq)

The smoke assets and process logs are saved in renders. Production media, local runtimes, model weights, and rendered results are excluded from Git. No paid service was used.
