# Prime-factor comparisons

The common question in these November 28, 2026 records is what smaller arithmetic problems determine about a larger one. At cutoff 511,006, an identity using smaller Mertens sums predicts 55 excess minus signs in the group with smallest prime factor 3. The full interval is balanced. A later experiment shows why repairing a group's deficit can destroy a match elsewhere. These results concern the stated identities, matchings and samples. The Riemann hypothesis estimate for the full Mertens sum remains open.

| Record | Result and evidence |
|---|---|
| [Factor pairing](Mobius_Factor_Pairing_2026-11-28.md) | Smallest-prime obstruction, restricted matching, and exact checks against an independent matching calculation. |
| [Factor exchanges](Mobius_Factor_Exchanges_Followup_2026-11-28.md) | A held-out failure exposes competition for partners. The revised exchange accounts for available partners before making a trade. [Protocols and recorded outputs](exchange-record/) |
| [Cross-scale cancellation](Mobius_Cross_Scale_Cancellation_2026-11-28.md) | Divisibility and least common multiples determine exact cancellation across overlapping groups. A common-factor calculation predicts the mean square of a rounding term. [Protocols and recorded outputs](scale-record/) |
| [Transfer to runners](Lonely_Runner_Mobius_Transfer_Review_2026-11-28.md) | Compares cancellation with modular shifts that protect a group of runners. Gives a restricted 18-runner argument and an exact example of the limits of pairwise summaries. Its literature-status comments are dated. |

The mathematical arguments are AI-assisted and require independent review. The cutoffs, tests and failed forecasts have the finite scopes given in the notes. The first three notes preserve their original source blocks. The fourth replaces a personal link with a relative link to the same cross-scale record.

## Replay

From this directory, unpack the 11 embedded source blocks into a fresh work directory and run the lightweight exact checks:

```sh
python3 extract_sources.py replay
python3 replay/runner/check.py
python3 replay/exchanges/verify_window.py 511006
```

The notes give the full-scale commands and endpoints. Use the corresponding extracted directory (`pairing`, `exchanges` or `scales`) as the working directory for those commands. Some scans require a C++17 compiler, and the cross-scale study requires NumPy and temporary storage. Its sample cutoffs, row data and binary array are regenerated from the specified seed.

[Additional pairing checks](pairing-checks/) recover the first study's smallest-prime totals, explicit pairs and an independent graph check. These scripts require NumPy and SciPy. For example, run `python3 pairing-checks/identity.py` to compare smaller-cutoff predictions with direct factorization at three cutoffs.
