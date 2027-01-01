# Golden-window conjecture, Theorem 3.2(3) — conditional Lean formalisation

Palomar Registry submission project for Theorem 3.2(3) of
Takuya Nemoto, *Resolution of the Golden-Window Conjecture and
Related Results on β-Transformations with a Hole and on the
Trinity-Infinity Series II Game* (Figshare DOI
10.6084/m9.figshare.35050300, a non-peer-reviewed preprint).

Along the curve where base and hole move together, the Hausdorff
dimension of the survivor set of the β-transformation with a hole
is strictly increasing and continuous on the golden window
`1/φ < δ < 2/3`, with end limits `0` at `δ ↓ 1/φ` and `1` at
`δ ↑ 2/3`.

The statement is **conditional**: the Lu–Steiner–Zou dimension
formula (Theorem 3.2(1)(2) of the paper, special cases of their
results, doi:10.1112/blms.70344) is an explicit hypothesis
(`LiteratureHypotheses`), not an axiom and not proved here.
The equilibrium-payoff set of the conjecture and box dimension
are not formalised.  See `formalization.yaml` for provenance,
automation disclosure and fidelity divergences.

## Layout

- `Challenge.lean` — the auditable statement surface (definitions,
  the `LiteratureHypotheses` class, and Theorem 3.2(3) with a
  deliberate `sorry`).
- `Solution.lean` — the same declarations, proved by delegation to
  the proof library.
- `GoldenWindowProof/Basic.lean` — the proof library: the existing
  golden-window formalisation ported to the Lean module system,
  with its four custom axioms removed (the dimension formula
  became the hypothesis above, `zStar_spec` is proved from it, and
  two unused axioms were deleted).  Theorems A–D of the paper are
  formalised in the existing development and are not part of this
  entry.
- `comparator.json` — Comparator configuration: the main theorem
  and the Challenge definitions, permitted axioms `propext`,
  `Classical.choice`, `Quot.sound`.

## Checking

```sh
lake exe cache get
lake build
lake comparator
```

`lake build` builds the library, Challenge (with its deliberate
`sorry` warning) and Solution.  `lake comparator` judges Solution
against Challenge in a sandbox: same statement and definitions,
no axioms beyond the three standard ones, kernel replay.

Toolchain: `leanprover/lean4:v4.35.0-rc2` with the matching
Mathlib, pinned in `lean-toolchain` and `lake-manifest.json`.

CI (`.github/workflows/build.yml`) fetches the Mathlib cache and runs
`lake build` on every push and pull request, and fails unless the only
`sorry` in code is the deliberate one in `Challenge.lean`.  The Palomar
judge (`lake comparator`) is not run in CI.

## What is verified, and what is not

Verified by Lean: Theorem 3.2(3) on the survivor set, from the stated
definitions and the explicit `LiteratureHypotheses`.  Not verified: the
Lu–Steiner–Zou dimension formula itself, the step from the survivor set
to the equilibrium-payoff set of the conjecture, and box dimension.
Theorems A–D are formalised in golden-window-resolution, not in this
entry.  The Palomar registration
`PALOMAR-2026-12-19-000318` v1 records a proof replay; it is not a peer
review, and no human expert has reviewed the statement or the proof.

## Use of language models

The formalisation and this README were made with the language model
Muse (Meta), as recorded under `automation` in `formalization.yaml`.
Claude Code (Anthropic) added the CI, `CITATION.cff`, `codemeta.json`
and the two sections above on 2026-12-21.  No language model is an
author.

## merely-true

The operator opened pull request #45 in `merely-true/merely-true` on
2026-12-19, adding this formalisation as one Lean file,
`MerelyTrue/GoldenWindow.lean`.  On 2027-01-02 it was still open and
not merged.  The file as first proposed named Takuya Nemoto as its
author and did not say that a language model made it.  On 2027-01-02
Claude Code added that statement to the file's header, in a commit on
the branch `add-golden-window` of the operator's fork.  The description
of the pull request is empty, and this session cannot edit it.

## Archive

Software Heritage archived this repository on 2026-12-23 at 02:52 UTC, at the operator's request (Save code now): snapshot
`swh:1:snp:bec5faf25a14f2d9dc7f6af331287fcb2f8c3bc0`, with `main` at
`swh:1:rev:345abc66773174983003db7726556238573c60a4`. Later commits are not in this snapshot.
The archive preserves the code; it is not a review and not an index.

## Licence

MIT.  See `LICENSE` at the repository root.
