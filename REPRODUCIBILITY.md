# Reproducibility

Run from the repository root with Python 3.9 or newer.

    python3 -I scripts/verify_repository.py
    python3 verification/src/replay.py

The independent standard-library replay evaluates all 8,704 terminal labelings across the three games by four-ply minimax, then checks the probability polynomials, rational counterexample, crossing transformation and the signs of the exact rational root bracket.

[Expected exact output](verification/logs/replay.txt) · [PDF build instructions](paper/BUILD.md) · [Visualization replay](visualization/README.md)
