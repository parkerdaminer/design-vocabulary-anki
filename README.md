# Design Vocabulary Anki Deck

Learn the design words that help you say exactly what you mean when talking to AI.

This is a free Anki deck based on the vocabulary from [index.how/to/articulate](https://index.how/to/articulate). The goal is practical recall: when you are prompting an LLM about interface design, typography, layout, motion, accessibility, components, or product copy, you should be able to use the real term instead of waving at the idea.

## Download

Recommended download:

[Download the latest `.apkg`](https://github.com/parkerdaminer/design-vocabulary-anki/releases/latest/download/design-vocabulary-articulation.apkg)

Repository copy:

[deck/design-vocabulary-articulation.apkg](deck/design-vocabulary-articulation.apkg)

## Install

1. Download `design-vocabulary-articulation.apkg`.
2. Open Anki desktop.
3. Choose `File > Import`, then select the `.apkg`.
4. Confirm the deck named `Design Vocabulary::Articulate Precisely`.
5. To study on AnkiMobile, sync Anki desktop to AnkiWeb, then sync AnkiMobile.

## What Is Inside

- 187 canonical notes.
- 374 generated cards.
- Two card types per term:
  - Recall the exact design term from a situation or definition.
  - Practice using that term when prompting an AI about design.

Example shape:

```text
Front:
The spacing problem between one specific pair of letters, such as A and V looking too far apart.
What is the exact design term?

Back:
Kerning
Meaning: Adjusting space between individual character pairs so a word looks visually even.
Say to an AI: Tighten the kerning on the logo wordmark where the letter pairs look uneven.
```

## Why This Exists

LLMs have absorbed a lot of professional design language. If you use the right term, you often get a better answer because the model can connect your prompt to the right body of examples, constraints, and conventions.

This deck is meant to help people build that vocabulary. Not to sound fancy. To be more precise.

Instead of saying:

```text
Make the text spacing less weird.
```

you can say:

```text
Tighten the kerning on the display type, but leave the tracking unchanged.
```

That difference matters.

## Transparency

- Source inspiration: [index.how/to/articulate](https://index.how/to/articulate)
- Card text: paraphrased and shaped for Anki recall.
- Source data: [data/design-vocabulary-cards.tsv](data/design-vocabulary-cards.tsv)
- Build script: [scripts/build_deck.py](scripts/build_deck.py)
- No tracking, add-ons, remote media, or hidden dependencies inside the deck.
- Current package was generated and tested with Anki desktop 25.09.4.

The source page listed 188 entries when this deck was created on June 16, 2026. `Empty state` appeared in two sections, so the deck merges it into one canonical note.

## Help Improve It

Please open an issue or pull request if a card is unclear, wrong, too wordy, missing a useful contrast, or could use a better AI prompt phrase.

Good updates include:

- A more accurate explanation.
- A better recall cue.
- A better "Say to an AI" phrase.
- A missing term designers actually use.
- A warning about two terms that are easy to confuse.

Start here:

- [Card update request](https://github.com/parkerdaminer/design-vocabulary-anki/issues/new?template=card_update.yml)
- [Missing term request](https://github.com/parkerdaminer/design-vocabulary-anki/issues/new?template=missing_term.yml)

See [CONTRIBUTING.md](CONTRIBUTING.md) for the card quality bar.

## Rebuild The Deck

You do not need to rebuild the deck to use it.

To rebuild after editing the TSV:

```bash
python3 scripts/build_deck.py
```

The script uses Anki's own Python package and exporter when Anki desktop is installed. It also imports the generated `.apkg` into a scratch collection to verify the package.

## License

See [LICENSE.md](LICENSE.md).

In short:

- Card data, generated deck, and docs are shared under CC BY 4.0.
- Build scripts are shared under MIT.
- This project is not affiliated with index.how or Anki.
