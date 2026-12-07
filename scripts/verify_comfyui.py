import json
from pathlib import Path
import subprocess
import time
from urllib.error import URLError
from urllib.request import Request, urlopen

root = Path(__file__).resolve().parents[1]
base = 'http://127.0.0.1:18219'
graph = {
    '1': {'class_type': 'EmptyImage', 'inputs': {'width': 64, 'height': 64, 'batch_size': 1, 'color': 3368601}},
    '2': {'class_type': 'SaveImage', 'inputs': {'filename_prefix': 'engine-smoke', 'images': ['1', 0]}},
}

def get(path, payload=None):
    request = Request(base + path, data=payload, headers={'Content-Type': 'application/json'})
    with urlopen(request, timeout=5) as response:
        return response.read()

with (root / 'renders/comfyui.log').open('w') as log:
    server = subprocess.Popen([root / 'scripts/run-comfyui', '--port', '18219', '--cpu'],
                              cwd=root, stdout=log, stderr=subprocess.STDOUT)
    try:
        for _ in range(90):
            if server.poll() is not None:
                raise RuntimeError('ComfyUI exited. See renders/comfyui.log.')
            try:
                get('/system_stats')
                break
            except URLError:
                time.sleep(1)
        else:
            raise TimeoutError('ComfyUI startup timed out')
        prompt_id = json.loads(get('/prompt', json.dumps({'prompt': graph}).encode()))['prompt_id']
        for _ in range(30):
            history = json.loads(get('/history/' + prompt_id))
            if prompt_id in history:
                name = history[prompt_id]['outputs']['2']['images'][0]['filename']
                image = get('/view?type=output&filename=' + name)
                assert image.startswith(b'\x89PNG')
                (root / 'renders/comfyui-smoke.png').write_bytes(image)
                print(f'ComfyUI graph completed: {prompt_id}')
                break
            time.sleep(1)
        else:
            raise TimeoutError('ComfyUI graph did not complete')
    finally:
        server.terminate()
        server.wait(timeout=15)
