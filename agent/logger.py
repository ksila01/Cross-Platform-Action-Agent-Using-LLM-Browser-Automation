import json, time, os, pathlib, datetime
from typing import Any, Dict

class RunLogger:
    def __init__(self, provider: str, run_dir: str | None = None):
        ts = datetime.datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
        self.run_dir = run_dir or os.path.join('runs', f'{provider}_{ts}')
        pathlib.Path(self.run_dir).mkdir(parents=True, exist_ok=True)
        self.log_file = os.path.join(self.run_dir, 'steps.jsonl')

    def _write(self, obj: Dict[str, Any]):
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(obj, ensure_ascii=False) + '\n')

    def start(self, step):
        self._t0 = time.time()
        self._write({"event":"start","step":step.name,"params":step.params,"ts":time.time()})

    def ok(self, step):
        self._write({"event":"ok","step":step.name,"durationMs":int((time.time()-self._t0)*1000)})

    def fail(self, step, err):
        self._write({"event":"fail","step":step.name,"error":str(err)})

    def save_screenshot(self, page, name: str):
        path = os.path.join(self.run_dir, f"{name}.png")
        page.screenshot(path=path)
        return path
