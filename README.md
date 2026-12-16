# Nine Minutes From Now

[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582?utm_source=github&utm_medium=readme) [![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/Buruhcrypto777/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582?utm_source=github&utm_medium=readme) [![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/Buruhcrypto777/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582?utm_source=github&utm_medium=readme)

A tiny entry for a make.fun contest that asks for the funniest
one-line excuse for hitting snooze once more.

The excuse in this repo leans on a familiar morning bargain: present
you is in no shape to be responsible, so the job gets handed to the
you who shows up nine minutes later. The trouble, of course, is who
that person turns out to be. The last few words carry the twist, so
nothing after them dilutes it.

## How it runs

`main.py` uses only the Python standard library. It checks that the
line fits the contest limits (a single line, at most 120 characters)
and then writes it to `entry.txt` inside the folder named by the
`OUTPUT_DIR` environment variable, falling back to `/output` when
that variable is unset. It needs no input and no network, and every
run produces exactly the same file.

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see `LICENSE`.
