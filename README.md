# ukisai-qengine-live

Near-live storyboard page for the UkisAI `Benchmark_configs` suite running on a
local QEngine A-KF endpoint (Qwen4-35B-A3B-KF4-DenseINT8, RTX 5090, concurrency 16).

- `index.html` — static page (GitHub Pages). Polls `data.json` every 30s.
- `data.json` — snapshot committed every ~5 minutes by `publish.py` on the host PC
  (Windows Scheduled Task `UkiSAI-QEngine-Live-Publish`), sourced from the local
  storyboard server on `127.0.0.1:18765`, which reads the benchmark runs' status/score
  files, QEngine `/api/stats`, and `nvidia-smi`. When the host is off, the page shows
  the last snapshot and marks itself STALE.

Live? https://paulp83.github.io/ukisai-qengine-live/
