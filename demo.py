"""Launch the packaged player or check its frozen models without training data."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys
import threading
import webbrowser

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--check", action="store_true", help="Check weights and a short generated stream, then exit")
    parser.add_argument("--arrangement-policy", choices=("phrase_guided", "phrase_guided_v1", "model_only"), default="phrase_guided",
                        help="Use phrase-guided music or the original model-only decoding")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")
    try:
        from infinite_chart.core import Config, audit_bars
        from infinite_chart.music import backbone_audit
        from infinite_chart.server import load_profile, make_server, resolve_arranger_factory, resolve_generator_factory
    except ModuleNotFoundError as exc:
        raise SystemExit(f"A dependency is missing: {exc.name}. Run setup_demo.py first.") from exc
    for kind in ("chart", "music"):
        if not (ROOT / f"artifacts/{kind}_training/active_model.json").is_file():
            raise SystemExit(f"The packaged {kind} model is missing. Extract the complete repository again.")
    chart_factory = resolve_generator_factory()
    music_factory = resolve_arranger_factory(arrangement_policy=args.arrangement_policy)
    profile = load_profile()
    if args.check:
        config = Config(seed=114514, bpm=180, difficulty=5)
        chart, music = chart_factory(config, profile), music_factory(config)
        if not chart.is_trained or not music.is_trained:
            raise RuntimeError("Both packaged models must be trained")
        bars = [music.arrange_bar(bar) for bar in chart.next_bars(8)]
        chart_report, alignment = audit_bars(bars, config), backbone_audit(bars)
        if chart_report["status"] != "passed" or not alignment["passed"]:
            raise RuntimeError("Packaged model generation check failed")
        print(json.dumps({"status": "passed", "config": asdict(config), "bars": len(bars),
                          "chart_checkpoint_sha256": chart.provenance["checkpoint_sha256"],
                          "music_checkpoint_sha256": music.provenance["checkpoint_sha256"],
                          "arrangement_policy": music.provenance.get("arrangement_policy", "model_only"),
                          "chart_audit": chart_report, "symbolic_alignment": alignment}, indent=2))
        return
    try:
        server = make_server(args.port, profile, chart_factory, music_factory)
    except OSError as exc:
        raise SystemExit(f"Could not use port {args.port}. Try --port {args.port + 1}. {exc}") from exc
    address = f"http://127.0.0.1:{server.server_port}"
    print(f"Infinite-Chart: {address}\nPress Start session in the browser. Ctrl+C stops the player.", flush=True)
    if not args.no_browser:
        opener = threading.Timer(0.5, webbrowser.open, args=(address,))
        opener.daemon = True
        opener.start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
