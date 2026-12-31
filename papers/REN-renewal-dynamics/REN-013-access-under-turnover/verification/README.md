# GTT-REN-013 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. Tested with Python 3.12.16 using only the standard library. All inputs are specified in the script. No network access or external data are required.

```sh
python verification/check.py
```

## Inputs and interpretation

The first check uses four positive early match probabilities and five values each for the conditional absence and backup probabilities. It constructs a joint probability table at each feasible endpoint and at independence. The printed example uses early match probability $1/2$, departure probability $3/4$, return probability $1/3$ given departure and backup probability $1/2$ conditional on a match.

The second check conditions on a departure and compares schedules for two substitutes and two clients. It enumerates all nine deterministic mappings from a binary signal to the actions A, B and skip. Under a uniform prior on the later client's needs, the smallest average failure probability lower-bounds the worst-case failure probability of any randomized rule. A deterministic rule using the signal attains that lower bound for both possible needs. Signal error $1/2$ represents an uninformative fair bit.

The reported failure is the probability of losing at least one baseline match in this two-client example. The script makes no claim about a larger market or a real participant. All probability checks use rational arithmetic.

## Expected output

```text
Matched turnover bounds for 100 parameter triples.
Targeted: late loss 0.0%, change in expected matches +0.500
Independent: late loss 12.5%, change in expected matches +0.375
Misaligned: late loss 25.0%, change in expected matches +0.250
Signal error 50%: minimax probability of any loss 50%
Signal error 20%: minimax probability of any loss 20%
Signal error 0%: minimax probability of any loss 0%
```
