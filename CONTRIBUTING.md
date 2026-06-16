# Contributing

Thanks for helping make this deck sharper.

The goal is not to collect impressive jargon. The goal is to help people recall useful design terms when they are working with AI, reviewing interfaces, or explaining design intent.

## Card Quality Bar

Each note should help with real use:

- `Term`: the canonical design term to recall.
- `Aliases`: common alternate names, only when genuinely useful.
- `Category`: the design area.
- `Cue`: a plain-English situation that should make someone retrieve the term.
- `Explanation`: a short paraphrased meaning.
- `AI Phrase`: a phrase someone could actually put in a prompt.
- `Contrast`: a warning about nearby terms, when confusion is likely.
- `Source`: where the term set or source inspiration came from.

Good cards are:

- Specific enough to recall one term.
- Short enough to review quickly.
- Practical enough to use in a prompt.
- Paraphrased, not copied from a source definition.
- Honest about uncertainty and term overlap.

## Request A Card Update

Open a card update issue when:

- The explanation is inaccurate.
- The cue retrieves the wrong term.
- The AI prompt phrase sounds unnatural.
- The card is too broad or too narrow.
- A contrast would prevent confusion.

Please include:

- The current term.
- What is wrong or unclear.
- Your suggested replacement text.
- A source or example if you have one.

## Add A Missing Term

Open a missing term issue when a term would help people talk to AI more precisely about design.

Good candidates:

- Common in professional design conversations.
- Useful in LLM prompts.
- Distinct from existing cards.
- Teachable with a concrete situation.

Avoid:

- Pure buzzwords.
- Company-specific terminology.
- Terms that require a whole course before they are useful.
- Definitions copied from another source.

## Pull Request Workflow

1. Edit [data/design-vocabulary-cards.tsv](data/design-vocabulary-cards.tsv).
2. Rebuild the deck:

   ```bash
   python3 scripts/build_deck.py
   ```

3. Confirm the script reports the expected note and card counts.
4. Include the updated `.tsv` and `.apkg` in the pull request.
5. Explain what changed and why.

## Style Notes

- Prefer direct language over academic phrasing.
- Use "Say to an AI" examples that sound like real design direction.
- Keep fronts unambiguous: one cue should point to one term.
- Use `Contrast` when two terms are easy to mix up.
- Do not include long quotations from source material.

## Code Of Conduct

Be useful, precise, and kind. If someone is trying to improve the deck in good faith, help them get to a better card.
