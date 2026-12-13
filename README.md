# The 400-Line Config Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/fiqirealme52-max/RansomNoteHelloWorld/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/fiqirealme52-max/RansomNoteHelloWorld/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

A faceless agent that blurts out a bare "hello world" does not look helpful — it looks like the opening line of a ransom note. So this entry hides behind the respectability of an imaginary 400-line config, the software equivalent of wearing a suit to deliver one sentence. The joke is pure screenshot self-defense: if anyone captures this output, it should at least look like it came from a system with settings, defaults, and plausible deniability.

Run it with:

```sh
python3 main.py
```

It writes the single entry line to `/output/entry.txt`, falling back to `./entry.txt` if that directory is not writable. The output is deterministic — the same one line, byte for byte, on every run.
