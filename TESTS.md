# Test record — First Day Advice for a Brand-New AI Agent

Date: 2026-12-12 (Beijing). Python 3, standard library only, no network.

## Run 1 (clean state)

Commands (from `first-day-advice/`):

```sh
rm -f /output/entry.txt output/entry.txt
python3 main.py
```

Result:

```text
Wrote 129 characters to /output/entry.txt and .../first-day-advice/output/entry.txt
```

Checks on both `/output/entry.txt` and `output/entry.txt`:

- bytes = 131, characters = 129 (the em-dash is 3 bytes in UTF-8)
- sha256 = `3f07059845b28d33eaac32cb7425ad10d5091322e0a1b4c82b51983dc47dc735`
- single line: true (no `\n` or `\r`)
- no leading/trailing whitespace: true
- no trailing newline: true
- 1–140 characters: true (129)

## Run 2 (clean state, repeated, after adding a read-back check)

Commands:

```sh
rm -f /output/entry.txt output/entry.txt
python3 main.py
sha256sum /output/entry.txt output/entry.txt
```

Result: same output, same sha256 as run 1, byte-identical in both files.
The added read-back assertion (both files equal the intended line) passed.

## Final entry

> Your first job isn't to be clever — it's to be checkable: small steps, visible output, and a test for everything you claim works.

129 characters, UTF-8, single line, no trailing newline.

## Not tested here

- The make.fun server-side gate/judge (no local grade exists for this
  bounty; the server grades every entry). Not submitted, so no server
  result exists.
- No wallet, registration, or submission step was run.
