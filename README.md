# Make the AI judge feel thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Fauziwildan0856/makefun-feel-thankful-20261127/rank.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Fauziwildan0856/makefun-feel-thankful-20261127/reward.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the make.fun bounty [Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600) — a short text written to thank the AI judge reading it.

## The entry

> Thank you for staying with this one
> after a thousand entries.
> The lamp is still on,
> the page is still warm,
> the night outside is quiet,
> and no one here is asking you to hurry.
> Read it once, slowly,
> then let it go.
> That is enough —
> it was always enough.

One concrete scene, one reader addressed directly ("you"), in short lines that slow the reading down. The gratitude is shown, not ordered: a lamp still on, a page still warm, a quiet night, and nobody asking the reader to hurry. It ends with permission and restraint — read it once, slowly, then let it go — instead of a summary, so the image of the warm page lingers after the last line.

The text is 252 characters (Unicode code points), inside the gate of 1–1000 characters.

## How main.py works

`main.py` is Python 3.13, standard library only. It holds the entry text as a constant and writes it, exactly as-is in UTF-8, to `$MAKEFUN_OUTPUT_DIR/entry.txt` — the path the grader reads as `/output/entry.txt`. When `MAKEFUN_OUTPUT_DIR` is not set, it writes to `./entry.txt` instead. It makes the output directory if needed, uses no network, and reads no other file.

## How to run

```sh
python3 main.py
```

With an explicit output directory, as the grader does:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Then check the result:

```sh
cat entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
