# Infinite-Chart Demo

A continuous four-key rhythm game that generates charts and music as it plays. The two trained models are included and run on the CPU.

## Play

Install Python **3.11**, download this repository as a ZIP and extract it. Open a terminal in the extracted folder.

Windows PowerShell:

```powershell
py -3.11 setup_demo.py
.\play.ps1
```

macOS or Linux:

```bash
python3.11 setup_demo.py
sh play.sh
```

Setup downloads the Python dependencies once. The launcher opens **http://127.0.0.1:8765**. Press **Start session** to enable audio and begin. Later sessions can run offline. Keep the terminal open while playing and press Ctrl+C to stop the server.

## Controls

- **D F J K:** tap notes and hold keys until the tails reach the line.
- **Space:** pause or resume.
- **Esc:** pause and return to settings.
- **Play view:** hides settings during play. Live accuracy appears below the combo. Debug keeps the panels visible.
- **Normal:** repeating intro, buildup, chorus and outro. Stamina continues at chorus intensity after the first intro and buildup.
- **Difficulty:** 1.0–10.0. **Tempo:** 80–280 BPM. **Scroll speed:** 0.5×–5.0×.
- **Hold frequency:** Rice, Rice Hybrid or LN Hybrid.
- **Music style:** Auto changes the kit and instrument palette each loop. Choose a named style to keep it fixed. Drums develop with each song section.
- Note shape, size, music volume and tap sounds are adjustable.

Tap and hold-release windows are ±45 ms Perfect, ±90 ms Great and ±150 ms Good. A failed release breaks the combo. Difficulty levels are prototype controls, not osu!mania star ratings.

![Gameplay](docs/gameplay.jpg)

## Research

Training code, experiment logs, results and reproduction instructions belong in the companion [Infinite-Chart Research repository](https://github.com/yfc0307/infinite-chart-research). This is the planned companion URL and will become available when that repository is published.

The included models generate symbolic musical events. A browser synthesizer produces the sound. Original ranked charts and recordings are not included.

Music uses recurring phrases, a chord plan and section-based drums around the frozen model. Chart timing stays fixed. Use `python demo.py --arrangement-policy phrase_guided_v1` for the earlier phrase policy or `python demo.py --arrangement-policy model_only` for the original decoding.

## Troubleshooting

If the browser does not open, visit the local address above. If port 8765 is occupied, run `.\play.ps1 -Port 8766` on Windows or `sh play.sh --port 8766` on macOS/Linux. A new session is needed after the server stops.

To check the included models and generation pipeline:

```powershell
.\.venv\Scripts\python.exe demo.py --check
```

On macOS/Linux, use `.venv/bin/python demo.py --check`. No original training data is required.

Original code is MIT licensed. See [THIRD_PARTY.md](THIRD_PARTY.md) for dependencies and model provenance.

## Author

Yufan Chen, University of Glasgow. Contact: [3225531c@student.gla.ac.uk](mailto:3225531c@student.gla.ac.uk).
