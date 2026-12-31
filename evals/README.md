# Evaluate a change

Run `python3 evals/check.py` from the repository root with Python 3.10 or newer. This checks local Markdown links and eight authored reference answers, including negative controls. No API key or packages are required. This command does not run a language model.

For a real comparison, run each prompt in [cases.json](cases.json) twice in fresh sessions with the same model and settings. Use a baseline session with the skill unavailable and another with the skill explicitly selected. Give the model only the prompt field. Record the date and model. Keep results outside the repo or under the ignored evals/results directory.

Save each run as one JSON object mapping all eight IDs to answer strings. Run `python3 evals/check.py path/to/answers.json` on each. A nonzero exit means at least one check needs review or the input is invalid. The script checks words and short phrases. It may reject good paraphrases and miss reversed numbers or negation.

Randomize which answer appears first. Ask a reader to compare factual accuracy, tone, clarity and fidelity to the brief separately. Mark a winner or a tie per dimension and record one reason. Reject invented facts and sample leakage even when the wording sounds better. Report counts and disagreements. Eight prompts cannot establish general performance.
