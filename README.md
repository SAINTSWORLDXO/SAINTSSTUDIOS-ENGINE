# SAINTS Studios Engine

Local creative production workspace for Apple Silicon. See AGENTS.md for working rules and docs/software-inventory.md for verification results.

- Production projects and source assets live in production.
- Reusable effects live in vfx. Start daily notes from research/daily/TEMPLATE.md.
- The project-local tools and models live in .runtime. Rendered outputs and logs live in renders.

From the project directory:

```sh
export PATH="$PWD/.runtime/node/bin:$PWD/.runtime/bin:$PATH"
./scripts/git-engine status
./scripts/run-comfyui
```

For the smoke test, run the following from the project root. The model verification requires the saved sample speech and source PNG.

```sh
.runtime/venv/bin/python scripts/verify_models.py
.runtime/venv/bin/python scripts/verify_comfyui.py
./scripts/render-smoke
npm run render:smoke -- --browser-executable="$PWD/scripts/chromium-smoke"
```

The FFmpeg video shows the test chart, SAM 2.1 mask and relative-depth image with speech audio. The Remotion composition reuses the scanline overlay from vfx. The Blender script attempts a headless default-scene render to the composition source PNG.

Use scripts/git-engine for Git commands. Git metadata is stored in .runtime/git-metadata because this session could not write a root .git entry. The initial history is local pending GitHub authentication.

To retest Blender from macOS Terminal with access to Metal:

```sh
.runtime/apps/Blender/Blender.app/Contents/MacOS/Blender -b -t 2 -P scripts/verify_blender.py
```

The point-in-time Python package list is in docs/python-packages.txt. The checked-out Python repositories and model weights are recorded in the inventory.
