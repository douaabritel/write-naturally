# Write Naturally

A Codex skill for editing formulaic prose without losing the writer’s voice or changing the facts.

**Before**

> I helped test three import formats in a prototype, highlighting my crucial role in digital transformation.

**After**

> I helped test three import formats in a prototype.

The word “helped” matters. Removing it could give the writer credit for work they shared with someone else.

## Install

With Git and Codex installed, run these commands on macOS or Linux.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/douaabritel/write-naturally.git "$HOME/.agents/skills/write-naturally"
```

If that folder already exists, check its contents before installing. Keep any customized copy somewhere safe. For an existing clone of this repository, update with `git -C "$HOME/.agents/skills/write-naturally" pull --ff-only`.

In Codex, type `$write-naturally` and add your request. The skill uses Markdown instructions. Python is only needed for the optional evaluation checks.

## Try it

| Goal | Prompt |
| --- | --- |
| Rewrite | `$write-naturally Shorten this email. Keep my opening and the deadline.` |
| Use my voice | `$write-naturally Use the two samples below for tone. Draft a follow-up using only the facts in my brief.` |
| Build a profile | `$write-naturally Compare these samples and draft a voice profile. Mark any guesses.` |
| Audit | `$write-naturally Flag generic claims in this essay. Explain what each one costs the reader. Leave the draft intact.` |
| Edit in French | `$write-naturally Raccourcis ce message en gardant le vouvoiement et les dates.` |

### How personal voice works

The default edit uses the writing already in front of it. For closer personalization, give the skill two or three redacted examples for a similar audience, or fill in the [profile template](examples/profile-template.md). Keep your private copy outside the repository.

A sample about a trip might teach the skill how directly you ask a question. The destination and the people on that trip have no place in a new email about an invoice. See [worked examples](examples/edits.md).

The skill does not train a model or automatically retain your samples. Text you supply can enter the model context. Remove sensitive details before sharing.

## What the checklist can tell you

The [120 checks](references/indicators.md) group observations adapted from Wikipedia’s writing guides. Some apply only to wiki markup and editing discussions. A repeated pattern can help locate a weak sentence. It cannot establish who wrote it. Keep intentional repetition, accurate technical terms and meaningful uncertainty.

## Development

Run `python3 evals/check.py` to check the reference answers and local links. See [evaluation instructions](evals/README.md) for comparing actual model outputs. Contributions are welcome. Include a fictional example and explain what should stay unchanged.

## Credits and licensing

See [source credits](NOTICE.md) and [license terms](LICENSE). Written materials use CC BY-SA 4.0. Python and workflow code use MIT.
