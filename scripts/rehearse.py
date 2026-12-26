#!/usr/bin/env python3
"""Prepare object-specific synthetic packets; never invokes a model or infrastructure."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "homelab"
DIRECTORY = {
    "home-assistant": "Entity state, integration configuration, application observations",
    "mosquitto": "Broker behavior, MQTT clients, configuration and telemetry",
    "network": "Device reachability and observed network attachment",
    "gateway": "Shared delivery path and transfer measurements",
}


def scenarios():
    return sorted(path.stem for path in (EXAMPLE / "scenarios").glob("*.json"))


def scenario_data(name):
    if name not in scenarios():
        raise ValueError(f"Unknown scenario: {name}")
    return json.loads((EXAMPLE / "scenarios" / f"{name}.json").read_text())


def render_start(name):
    data = scenario_data(name)
    directory = "\n".join(f"- {key}: {DIRECTORY[key]}" for key in data["packets"])
    return f"SYNTHETIC TRIAL\n\n{data['question']}\n\nObject directory:\n{directory}"


def render_packet(name, object_id, *, resume=False):
    data = scenario_data(name)
    if object_id not in DIRECTORY or object_id not in data["packets"]:
        raise ValueError(f"Unknown object for {name}: {object_id}")
    packets = data.get("resume", {}) if resume else data["packets"]
    if object_id not in packets:
        raise ValueError(f"No resume packet for {object_id} in {name}")
    folder = EXAMPLE / object_id
    document = (folder / "OBJECT.md").read_text()
    personality = folder / "PERSONALITY.md"
    if personality.is_file():
        document += f"\nPersonality:\n{personality.read_text()}\n"
    # Context is explicitly limited to the example's authored local knowledge file.
    context_path = folder / "knowledge.md"
    context = context_path.read_text() if context_path.exists() else "No additional fixture context."
    return (
        f"SYNTHETIC WORKER PACKET — {object_id}\n\n{document}\n"
        f"Context:\n{context}\n\n"
        f"Evidence:\n{packets[object_id]}\n\n"
        "Handle the supervisor's separately supplied request for this semantic object. "
        "Use the evidence where relevant. Preserve useful owned work and return the "
        "smallest unresolved external question for delegation. Further unavailable "
        "observations must be reported as unavailable."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    for command in ("start", "packet", "reveal"):
        sub = commands.add_parser(command)
        sub.add_argument("scenario", choices=scenarios())
        if command == "packet":
            sub.add_argument("object")
            sub.add_argument(
                "--resume", action="store_true", help="use only the replacement worker's evidence"
            )
    args = parser.parse_args()
    if args.command == "list":
        print("\n".join(scenarios()))
    elif args.command == "start":
        print(render_start(args.scenario))
    elif args.command == "packet":
        try:
            print(render_packet(args.scenario, args.object, resume=args.resume))
        except ValueError as error:
            parser.error(str(error))
    else:
        print("EVALUATOR ONLY — reveal after recording the final answer")
        print(json.dumps(scenario_data(args.scenario)["evaluation"], indent=2))


if __name__ == "__main__":
    main()
