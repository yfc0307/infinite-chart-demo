# Package verification

Checked on 11 December 2026 using Python 3.10.20, NumPy 1.26.4 and PyTorch 2.11.0+cu128. Model inference used the CPU.

- Both checkpoint hashes matched the frozen models.
- The standalone `demo.py --check` command loaded both models and generated eight valid bars without source training data.
- HTTP checks covered all six combinations of Normal/Stamina and Rice/Rice Hybrid/LN Hybrid at 180 BPM, difficulty 10 and seed 114514.
- All 288 generated bars passed chart-constraint and symbolic music-alignment checks.
- Retrying a generation request returned the same cached response.
- The page, JavaScript modules, stylesheet and health endpoint loaded successfully.
- The packaged gameplay code matched the tested player source byte for byte.

Checks used the existing Python environment and imported runtime code from this package. Installing dependencies into a fresh environment and running on macOS/Linux were not exercised. No retraining or transcription extraction occurred during packaging.
