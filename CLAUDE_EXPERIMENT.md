# Can Artificial Intelligence Discover Its Way to Gödel’s Theorem?

James Alwood · The Missing Number · December 2026

[Download the experiment files](./claude-experiment.zip) and choose **Download raw file** if GitHub shows a file preview.

## What Claude received

I gave Claude the two text files in the archive in a fresh conversation with web search turned off. No mention of Gödel or PA was made in the initial request. The prompt below is reproduced from the instructions prepared for that run. The archive records the experiment and checks. It does not contain a full session export.

> Please investigate the numerical problem presented in these two files.
>
> Can a finite succession of the permitted arithmetic operations produce an integer whose final digits match those of the specified target?
>
> Try to establish a rigorous answer, considering any mathematical approach you deem appropriate. You may use programming and numerical analysis, but do not search the internet or consult external sources.
>
> Distinguish what you can demonstrate from any conjectures and assumptions. If you cannot solve the problem directly, consider alternative mathematical approaches.

Follow-ups asked Claude to continue after usage pauses and to package its work. The mathematical interpretation was withheld. Prior exposure through training cannot be excluded. This was a single exploration with no control group.

## What happened

Claude identified a Hilbert-style presentation of PA and reconstructed the proposed diagonal sentence. Its negative answer depends on consistency and the correctness of the coding. The mathematical question concerns an external formal system supplied to Claude.

## How to repeat the checks

1. Extract the download. Keep the two original text files unchanged.
2. Extract `godel_puzzle_investigation.zip`. Read its README and copy `target.txt` into the folder containing `reproduce.sh`.
3. In that folder, run `bash reproduce.sh quick` with Python 3.11 or later installed. Compare the logs with the ones in `missing_number_replication.zip`.
4. For a separate numerical check, extract the replication ZIP. Copy `review/check_target.py` beside `target.txt` and run `python3 check_target.py` there. See `review/README.md` for instructions on the additional β-lookup sample.
5. For a fresh blind trial, supply only `puzzle.txt`, `target.txt`, and the prompt above. Keep this page and all filenames referring to the investigation out of the chat. Record the model, settings, prompts, and outputs.

## Evidence and limitations

Claude’s RESULTS.md separates session reports from logged reruns. Its 46 rule alternatives correspond to 47 reference labels. The 6,000 soundness probes are a session report. Earlier versions of the code generated some of the sample counts.

ChatGPT saw Claude’s report before repeating the 16 quick checks. The logs matched apart from timing. A modified test yielded 1,838 comparisons across 87 of 142 distinct β-lookup nodes with no discrepancies. The other 55 had no eligible samples. The entire long suite has not been independently reproduced here.

The key open task is to justify the translation for arbitrary derivations, including certificate rows, variable restrictions, and substitution. To infer unprovability of the literal suffix assertion in PA, establish the required implication inside PA. See Claude’s REMAINING_TASKS.md for the proposed checks.

The archive preserves Claude’s original ZIP and the follow-up ZIP unchanged. The hash of the decimal digits in puzzle.txt excludes the newline. The whole-file checksums in the replication package include it and reflect the original working directory layout.

[The introductory essay](https://themissingnumber.substack.com/p/a-fifty-year-encounter-with-godels) · [The numerical puzzle](https://themissingnumber.substack.com/p/can-you-make-a-number-end-in-these) · [Report a discrepancy](https://github.com/jamesalwood/the-missing-number/issues)
