from __future__ import annotations

import json
from pathlib import Path
from textwrap import dedent

import pytest


def _schema_path() -> Path:
    return Path(__file__).resolve().parents[1] / "src" / "tools" / "card_schema.json"


@pytest.fixture()
def cards_dir(tmp_path: Path) -> Path:
    cards = tmp_path / "cards"
    cards.mkdir(parents=True, exist_ok=True)
    return cards


def test_validate_cards_accepts_valid_json(cards_dir: Path):
    valid = {
        "id": "SET1_001",
        "name_de": "Testbestie",
        "set_id": "SET1",
        "element": "neutral",
        "card_type": "Beast",
        "beast_hp": 10,
        "rarity": "common",
        "numbers_cap": 3,
        "effect": [{"type": "damage", "params": {"amount": 2}}],
        "rules_text_de": "Fügt 2 Schaden zu.",
        "art_prompt": "A neutral beast card, clean style"
    }
    (cards_dir / "ok.json").write_text(json.dumps(valid, ensure_ascii=False), encoding="utf-8")

    from src.tools.validate_cards import validate_cards_in_dir

    errors = validate_cards_in_dir(cards_dir=cards_dir, schema_path=_schema_path())
    assert errors == []


def test_validate_cards_rejects_missing_required(cards_dir: Path):
    invalid = {
        "id": "SET1_002",
        "name_de": "Ungültig",
        "set_id": "SET1",
        "element": "neutral",
        "card_type": "Spell",
        "rarity": "common",
        "numbers_cap": 3,
        "effect": [],
        "rules_text_de": "Text",
        "art_prompt": "Prompt"
    }
    # missing required: none actually missing here; instead we add forbidden beast_hp for Spell
    invalid["beast_hp"] = 5
    (cards_dir / "bad.json").write_text(json.dumps(invalid, ensure_ascii=False), encoding="utf-8")

    from src.tools.validate_cards import validate_cards_in_dir

    errors = validate_cards_in_dir(cards_dir=cards_dir, schema_path=_schema_path())
    assert len(errors) == 1
    assert "beast_hp" in errors[0]


def test_validate_cards_accepts_yaml(cards_dir: Path):
    yaml_text = dedent(
        """
        id: SET1_003
        name_de: YAML Karte
        set_id: SET1
        element: water
        card_type: Item
        rarity: uncommon
        numbers_cap: 1
        effect:
          - type: buff
            params:
              stat: atk
              amount: 1
        rules_text_de: "Erhöht Angriff um 1."
        art_prompt: "A water-themed item card"
        """
    ).strip()

    (cards_dir / "ok.yaml").write_text(yaml_text, encoding="utf-8")

    from src.tools.validate_cards import validate_cards_in_dir

    errors = validate_cards_in_dir(cards_dir=cards_dir, schema_path=_schema_path())
    assert errors == []
