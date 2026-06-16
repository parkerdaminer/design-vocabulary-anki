#!/usr/bin/env python3
"""Build and verify the Design Vocabulary Anki package from TSV card data."""

from __future__ import annotations

import argparse
import csv
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "data" / "design-vocabulary-cards.tsv"
DEFAULT_OUTPUT = ROOT / "deck" / "design-vocabulary-articulation.apkg"
DECK_NAME = "Design Vocabulary::Articulate Precisely"
MODEL_NAME = "Design Vocabulary Recall"
ANKI_CHILD_ENV = "DESIGN_VOCAB_ANKI_BUILDER_CHILD"

CSS = """
.card {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  color: #171717;
  background: #fafafa;
  font-size: 18px;
  line-height: 1.45;
  text-align: left;
}
.wrap {
  max-width: 720px;
  margin: 0 auto;
  padding: 24px;
}
.kicker {
  color: #737373;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: .08em;
  text-transform: uppercase;
}
.cue {
  margin-top: 14px;
  font-size: 24px;
  line-height: 1.25;
}
.term {
  margin: 12px 0 8px;
  font-size: 34px;
  font-weight: 750;
  line-height: 1.1;
}
.aliases, .contrast, .source {
  color: #525252;
  font-size: 14px;
}
.block {
  margin-top: 16px;
  padding-top: 14px;
  border-top: 1px solid #e5e5e5;
}
.label {
  display: block;
  margin-bottom: 4px;
  color: #737373;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: .06em;
  text-transform: uppercase;
}
""".strip()

TEMPLATES = [
    {
        "name": "Recall exact term",
        "qfmt": """
<div class="wrap">
  <div class="kicker">{{Category}}</div>
  <div class="cue">{{Cue}}</div>
  <div class="block"><span class="label">Recall</span>What is the exact design term?</div>
</div>
""".strip(),
        "afmt": """
{{FrontSide}}
<hr>
<div class="wrap">
  <div class="term">{{Term}}</div>
  {{#Aliases}}<div class="aliases"><strong>Also:</strong> {{Aliases}}</div>{{/Aliases}}
  <div class="block"><span class="label">Meaning</span>{{Explanation}}</div>
  <div class="block"><span class="label">Say to an AI</span>{{AI Phrase}}</div>
  {{#Contrast}}<div class="block contrast"><span class="label">Do not confuse with</span>{{Contrast}}</div>{{/Contrast}}
  <div class="source">Source base: {{Source}}</div>
</div>
""".strip(),
    },
    {
        "name": "Use with AI",
        "qfmt": """
<div class="wrap">
  <div class="kicker">{{Category}}</div>
  <div class="term">{{Term}}</div>
  <div class="block"><span class="label">Use it</span>How would you use this term when directing an AI about design?</div>
</div>
""".strip(),
        "afmt": """
{{FrontSide}}
<hr>
<div class="wrap">
  <div class="block"><span class="label">Meaning</span>{{Explanation}}</div>
  <div class="block"><span class="label">Prompt phrase</span>{{AI Phrase}}</div>
  {{#Contrast}}<div class="block contrast"><span class="label">Watch out</span>{{Contrast}}</div>{{/Contrast}}
</div>
""".strip(),
    },
]


def bundled_anki_python() -> Path:
    return (
        Path.home()
        / "Library"
        / "Application Support"
        / "AnkiProgramFiles"
        / ".venv"
        / "bin"
        / "python"
    )


def can_import_anki() -> bool:
    try:
        import anki  # noqa: F401
    except ImportError:
        return False
    return True


def maybe_reexec_with_anki_python() -> bool:
    if os.environ.get(ANKI_CHILD_ENV) == "1" or can_import_anki():
        return False

    python_path = bundled_anki_python()
    if not python_path.exists():
        raise SystemExit(
            "Could not import Anki's Python package. Install Anki desktop first, "
            "or run this script with a Python environment that has Anki available."
        )

    env = os.environ.copy()
    env[ANKI_CHILD_ENV] = "1"
    subprocess.run([str(python_path), str(Path(__file__).resolve()), *sys.argv[1:]], check=True, env=env)
    return True


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    fields: list[str] | None = None
    data_lines: list[str] = []

    with path.open(encoding="utf-8", newline="") as f:
        for line in f:
            if line.startswith("#fields:"):
                fields = line.removeprefix("#fields:").rstrip("\n").split("\t")
            elif line.startswith("#"):
                continue
            elif line.strip():
                data_lines.append(line)

    if fields is None:
        raise ValueError(f"{path} is missing a #fields: header")

    rows = []
    for row in csv.reader(data_lines, delimiter="\t"):
        if len(row) != len(fields):
            raise ValueError(f"Expected {len(fields)} fields, got {len(row)}: {row!r}")
        rows.append(dict(zip(fields, row, strict=True)))

    terms = [row["Term"] for row in rows]
    duplicates = sorted({term for term in terms if terms.count(term) > 1})
    if duplicates:
        raise ValueError(f"Duplicate canonical terms: {duplicates}")
    return fields, rows


def category_tag(category: str) -> str:
    import re

    normalized = re.sub(r"[^a-z0-9]+", "_", category.lower()).strip("_")
    return f"category_{normalized}"


def build_apkg(data_path: Path, output_path: Path) -> tuple[int, int]:
    from anki.collection import Collection
    from anki.exporting import AnkiPackageExporter

    fields, rows = read_rows(data_path)
    tmp_dir = Path(tempfile.mkdtemp(prefix="design-vocab-anki-build-"))
    collection_path = tmp_dir / "collection.anki2"
    col = Collection(str(collection_path))
    try:
        deck_id = col.decks.id(DECK_NAME)
        if deck_id is None:
            raise RuntimeError(f"Could not create deck {DECK_NAME!r}")
        col.decks.select(deck_id)

        notetype = col.models.new(MODEL_NAME)
        notetype["css"] = CSS
        notetype["sortf"] = 0
        for field in fields:
            col.models.add_field(notetype, col.models.new_field(field))
        for template_config in TEMPLATES:
            template = col.models.new_template(template_config["name"])
            template["qfmt"] = template_config["qfmt"]
            template["afmt"] = template_config["afmt"]
            col.models.add_template(notetype, template)
        col.models.add(notetype)

        for row in rows:
            note = col.new_note(notetype)
            for field in fields:
                note[field] = row[field]
            note.tags = ["design_vocab", "index_how", category_tag(row["Category"])]
            col.add_note(note, deck_id)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        if output_path.exists():
            output_path.unlink()
        exporter = AnkiPackageExporter(col)
        exporter.includeSched = False
        exporter.includeMedia = True
        exporter.exportInto(str(output_path))
        return len(rows), len(rows) * len(TEMPLATES)
    finally:
        col.close()
        shutil.rmtree(tmp_dir, ignore_errors=True)


def item_names(items: object) -> list[str]:
    names = []
    for item in items:
        if hasattr(item, "name"):
            names.append(str(item.name))
        else:
            names.append(str(item["name"]))
    return names


def verify_apkg(path: Path) -> tuple[int, int, list[str], list[str]]:
    from anki.collection import Collection
    from anki.importing.apkg import AnkiPackageImporter
    from anki.lang import set_lang

    set_lang("en_US")
    tmp_dir = Path(tempfile.mkdtemp(prefix="design-vocab-anki-import-test-"))
    collection_path = tmp_dir / "collection.anki2"
    col = Collection(str(collection_path))
    try:
        importer = AnkiPackageImporter(col, str(path))
        importer.run()
        return (
            col.note_count(),
            col.card_count(),
            item_names(col.decks.all_names_and_ids()),
            item_names(col.models.all_names_and_ids()),
        )
    finally:
        col.close()
        shutil.rmtree(tmp_dir, ignore_errors=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--skip-verify", action="store_true")
    return parser.parse_args()


def main() -> None:
    if maybe_reexec_with_anki_python():
        return

    args = parse_args()
    expected_notes, expected_cards = build_apkg(args.data, args.out)
    print(f"Wrote {args.out}")
    print(f"Expected notes: {expected_notes}")
    print(f"Expected cards: {expected_cards}")

    if not args.skip_verify:
        note_count, card_count, deck_names, notetype_names = verify_apkg(args.out)
        print(f"Imported notes: {note_count}")
        print(f"Imported cards: {card_count}")
        print(f"Decks: {', '.join(deck_names)}")
        print(f"Notetypes: {', '.join(notetype_names)}")


if __name__ == "__main__":
    main()
