"""Verwerk een aanvraag zonder persoonsgegevens of externe verbindingen."""
import argparse
import json
from pathlib import Path
import re


def summarize_request(request):
    if not isinstance(request, dict) or set(request) != {"request_id", "service", "attachments"}:
        raise ValueError("Verwacht request_id, service en attachments.")
    if not isinstance(request["request_id"], str) or not re.fullmatch(r"REQ-[0-9]{4}", request["request_id"]):
        raise ValueError("request_id moet het formaat REQ-1234 hebben.")
    if request["service"] not in ("inkomen", "ondersteuning"):
        raise ValueError("Onbekende voorziening.")
    attachments = request["attachments"]
    if type(attachments) is not int or not 0 <= attachments <= 20:
        raise ValueError("attachments moet een geheel getal tussen 0 en 20 zijn.")
    return {"request_id": request["request_id"], "service": request["service"],
            "status": "ready" if attachments else "incomplete"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = summarize_request(json.loads(args.input.read_text()))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
