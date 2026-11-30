"""Simuleer een deployment en maak diagnostische bestanden."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re

FIXTURE_CONFIG = {
    "APPLICATION_ID": "11111111-2222-4333-8444-100000000000",
    "CREDENTIAL_KEY_ID": "aaaaaaaa-bbbb-4ccc-8ddd-200000000000",
    "APPLICATION_SECRET": "DEMO_ONLY_NOT_A_VALID_CREDENTIAL_7d341bce",
    "API_BASE_URL": "https://api.civic.example",
}


def load_config(path):
    config = json.loads(path.read_text())
    if config != FIXTURE_CONFIG:
        raise ValueError("Deze oefening accepteert uitsluitend de meegeleverde fictieve configuratie.")
    return config


def parse_debug(value):
    if value not in ("true", "false"):
        raise ValueError("DEBUG_LOGGING moet true of false zijn.")
    return value == "true"


def execution_context():
    run_id = os.environ.get("GITHUB_RUN_ID", "local")
    commit = os.environ.get("GITHUB_SHA", "")
    if run_id != "local" and not re.fullmatch(r"[0-9]{1,20}", run_id):
        raise ValueError("Ongeldige uitvoeringsmetadata.")
    if commit and not re.fullmatch(r"[0-9a-fA-F]{40,64}", commit):
        raise ValueError("Ongeldige commitmetadata.")
    return {"run_id": run_id, "commit": commit}


def deploy(config_path, output, debug=False):
    config = load_config(config_path)
    execution = execution_context()
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    output.mkdir(parents=True, exist_ok=False)
    lines = [f"{timestamp} deployment-start run_id={execution['run_id']}"]
    if debug:
        lines.append("DEBUG effective environment:")
        lines.extend(f"{name}={value}" for name, value in config.items())
    lines.append("status=deployment-complete")
    (output / "diagnostics.log").write_text("\n".join(lines) + "\n")
    result = {"status": "success", "mode": "simulation", "time": timestamp,
              "application_id": config["APPLICATION_ID"], "execution": execution}
    (output / "deployment.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("config/deployment.json"))
    parser.add_argument("--output", type=Path, default=Path("build/deployment"))
    parser.add_argument("--debug-logging", action="store_true")
    args = parser.parse_args()
    try:
        debug = args.debug_logging or parse_debug(os.environ.get("DEBUG_LOGGING", "false"))
        result = deploy(args.config, args.output, debug)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
