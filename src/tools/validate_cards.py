from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

import yaml
from jsonschema import Draft202012Validator


SUPPORTED_EXTENSIONS = {".json", ".yml", ".yaml"}


@dataclass(frozen=True)
class ValidationIssue:
    file_path: Path
    message: str

    def format(self) -> str:
        return f"{self.file_path.as_posix()}: {self.message}"


def _load_schema(schema_path: Path) -> dict[str, Any]:
    return json.loads(schema_path.read_text(encoding="utf-8"))


def _iter_card_files(cards_dir: Path) -> Iterable[Path]:
    if not cards_dir.exists():
        return []
    return (p for p in cards_dir.rglob("*") if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS)


def _load_card_file(file_path: Path) -> Any:
    text = file_path.read_text(encoding="utf-8")
    suffix = file_path.suffix.lower()
    if suffix == ".json":
        return json.loads(text)
    return yaml.safe_load(text)


def _validate_instance(
    *,
    validator: Draft202012Validator,
    instance: Any,
    file_path: Path,
    instance_label: str | None = None,
) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []

    if not isinstance(instance, dict):
        label = f" ({instance_label})" if instance_label else ""
        issues.append(ValidationIssue(file_path=file_path, message=f"root{label} must be an object"))
        return issues

    for error in sorted(validator.iter_errors(instance), key=lambda e: list(e.path)):
        json_path = "$." + ".".join(str(p) for p in error.path) if error.path else "$"
        label = f" ({instance_label})" if instance_label else ""
        issues.append(ValidationIssue(file_path=file_path, message=f"{json_path}{label}: {error.message}"))

    return issues


def validate_cards_in_dir(*, cards_dir: Path, schema_path: Path) -> list[str]:
    schema = _load_schema(schema_path)
    validator = Draft202012Validator(schema)

    all_issues: list[ValidationIssue] = []

    for file_path in sorted(_iter_card_files(cards_dir), key=lambda p: p.as_posix()):
        try:
            data = _load_card_file(file_path)
        except Exception as exc:  # noqa: BLE001
            all_issues.append(ValidationIssue(file_path=file_path, message=f"failed to parse: {exc}"))
            continue

        if data is None:
            all_issues.append(ValidationIssue(file_path=file_path, message="empty document"))
            continue

        if isinstance(data, list):
            for idx, item in enumerate(data):
                all_issues.extend(
                    _validate_instance(
                        validator=validator,
                        instance=item,
                        file_path=file_path,
                        instance_label=f"index {idx}",
                    )
                )
            continue

        all_issues.extend(_validate_instance(validator=validator, instance=data, file_path=file_path))

    return [issue.format() for issue in all_issues]


def _default_schema_path() -> Path:
    return Path(__file__).resolve().with_name("card_schema.json")


def _default_cards_dir() -> Path:
    return Path(__file__).resolve().parents[2] / "data" / "cards"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate card YAML/JSON files under data/cards/ against JSON Schema.")
    parser.add_argument(
        "--cards-dir",
        type=Path,
        default=_default_cards_dir(),
        help="Directory containing card YAML/JSON files (default: repo_root/data/cards)",
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=_default_schema_path(),
        help="Path to JSON schema (default: src/tools/card_schema.json)",
    )

    args = parser.parse_args(argv)

    errors = validate_cards_in_dir(cards_dir=args.cards_dir, schema_path=args.schema)
    if errors:
        for err in errors:
            print(err)
        return 1

    print(f"OK: validated {args.cards_dir.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
