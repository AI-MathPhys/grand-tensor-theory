"""Finite checks for GTT-REN-013. Only Python's standard library is needed."""

from fractions import Fraction as F
from itertools import product


def coupled_outcomes(alpha, absence, backup, overlap):
    """Joint table for absence and backup conditional on an early match."""
    law = {
        (1, 1): overlap,
        (1, 0): absence - overlap,
        (0, 1): backup - overlap,
        (0, 0): 1 - absence - backup + overlap,
    }
    assert min(law.values()) >= 0 and sum(law.values()) == 1
    assert sum(d * p for (d, _), p in law.items()) == absence
    assert sum(b * p for (_, b), p in law.items()) == backup
    late_loss = alpha * sum(p for (d, b), p in law.items() if d and not b)
    return late_loss


def check_turnover():
    """Check the sharp endpoints, including zero absence and full backup."""
    grid = [F(i, 4) for i in range(5)]
    for alpha, absence, backup in product(grid[1:], grid, grid):
        lo = max(0, absence + backup - 1)
        hi = min(absence, backup)
        losses = [coupled_outcomes(alpha, absence, backup, joint)
                  for joint in (lo, absence * backup, hi)]
        assert max(losses) == alpha * min(absence, 1 - backup)
        assert min(losses) == alpha * max(0, absence - backup)
        assert losses[1] == alpha * absence * (1 - backup)
    print("Matched turnover bounds for 100 parameter triples.")

    alpha, leave, back, backup = F(1, 2), F(3, 4), F(1, 3), F(1, 2)
    absence = leave * (1 - back)
    for name, joint in [("Targeted", min(absence, backup)),
                        ("Independent", absence * backup),
                        ("Misaligned", max(0, absence + backup - 1))]:
        loss = coupled_outcomes(alpha, absence, backup, joint)
        gain = alpha - loss
        assert gain > 0
        print(f"{name}: late loss {float(loss):.1%}, "
              f"change in expected matches +{float(gain):.3f}")


def check_online():
    """Each substitute can serve once. The second arrival needs A or B."""
    names = ("A", "B")
    for required in names:
        assert any(first != required for first in names)  # offline feasibility
    # A signal names the substitute needed tomorrow, with symmetric error.
    # Each pure policy maps the two possible signals to today's choice.
    # Skipping today loses the first protected match immediately.
    policies = list(product(("A", "B", "skip"), repeat=2))

    def failure(policy, required, error):
        return sum((1 - error if signal == required else error)
                   for signal, first in zip(names, policy)
                   if first in ("skip", required))

    for error in (F(1, 2), F(1, 5), F(0)):
        risks = [[failure(rule, target, error) for target in names]
                 for rule in policies]
        # The uniform prior lower-bounds worst-case failure for any mixture
        # of policies. One rule attains this lower bound in both scenarios.
        lower = min(sum(row) / 2 for row in risks)
        upper = min(max(row) for row in risks)
        assert lower == upper == error
        print(f"Signal error {float(error):.0%}: "
              f"minimax probability of any loss {float(upper):.0%}")


if __name__ == "__main__":
    check_turnover()
    check_online()
