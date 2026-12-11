# Dependencies and models

Original Infinite-Chart code and the included trained checkpoints are distributed under the MIT license in this repository.

Runtime dependencies are installed separately:

- NumPy, BSD-3-Clause, https://numpy.org/
- PyTorch, BSD-style license and bundled dependency notices, https://pytorch.org/
- Python, Python Software Foundation License, https://www.python.org/

The models were trained on selected ranked osu!mania charts and estimated music transcriptions. Dataset statistics calibrate generation. The package includes trained weights and aggregate statistics. Source recordings, ranked chart files and transcription caches are not distributed.

The chart checkpoint contains 563,892 model parameters and the music checkpoint contains 647,247. Both run on the CPU. The player synthesizes generated symbolic musical events in the browser. Checkpoint hashes and packaging provenance are recorded in `MODEL_MANIFEST.json`.
