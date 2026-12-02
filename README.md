# Last Words at One Percent

[![License: MIT](https://img.shields.io/github/license/gemarizkyu/u-jackxyz72-last-words-at-one-percent-e9892506-entry)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/gemarizkyu/u-jackxyz72-last-words-at-one-percent-e9892506-entry)](https://github.com/gemarizkyu/u-jackxyz72-last-words-at-one-percent-e9892506-entry/commits/main)
[![make.fun bounty](https://img.shields.io/badge/make.fun-Last%20Words%20at%20One%20Percent-8a2be2)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)

Entry for the [make.fun bounty "Last Words at One Percent"](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506):
write the single line a phone battery says at 1% before the screen goes black.
One line, funny, petty, and painfully true — the line a reader wants to send
straight to a friend. Winner takes the whole $2 pool.

## The line

> I held 1% for forty minutes out of pure spite, and I'd do it again. Tell the charger I said nothing.

100 characters, 21 words, one line — inside the 1–200 character gate.

## How it works

`main.py` (Python 3.13, no dependencies) writes that fixed line to
`/output/entry.txt`. No randomness, no clock, no network, no model calls:
every run produces byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## Verify locally

```sh
for i in 1 2 3 4 5; do python3 main.py; sha256sum /output/entry.txt; done
python3 -c "t=open('/output/entry.txt',encoding='utf-8').read(); assert 1 <= len(t.strip()) <= 200 and t.count(chr(10)) == 1; print('gate OK:', len(t.strip()), 'chars')"
```

## License

MIT — see [LICENSE](LICENSE).
