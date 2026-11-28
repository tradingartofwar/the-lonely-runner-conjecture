# Prospective ordinary-draw trial
The adjacent protocol was frozen, then the hash of the secret random seed was announced before inputs were generated, then the input digest was announced before scoring. Hashes are included beside their artifacts. The research evidence is outside the hosted Observatory.

## Replay
With a local checkout of tradingartofwar/the-lonely-runner-conjecture at 043bdb0ad78d143deb96da83e395148edbcf0194, run from this directory:

```sh
python3 build_panel.py /path/to/checkout
python3 score.py /path/to/checkout
gzip -dc witnesses.jsonl.gz | sha256sum
```

The ordered inputs hash is d54b25ec14d74bdb481800bc97b94ca0220a657af7a5b9b90d32b7b84be38153. The uncompressed ordered witness ledger hash is 0f74bcf8aa3f993b963d97fe75b7642a3276a5f75e31849c511e7ff12c5d7efe. Timings in summary.json vary by run. Per ledger row, grid has one entry for each subset mask 0–15, with ascending low-order bits selecting the listed weights. A certificate [a,q,m] means time a/q, exact minimum distance m/q, checked against all 15 other speeds. Null means abstention. The baselines support positive weights only and were run only at the stationary reference. All 16 references were scored under the two grid stages alone, and the reference runner may have a different time from other runners.

Of 8,192 raw draws, 7,030 were primitive and 3,130 were fresh; no within-panel repeats. Every primitive draw in each of the two smallest bands was already opened. Two larger bands returned 1,383 and 1,747 cases. Both baselines with both fallback stages scored 3,130/3,130 stationary. The adaptive baseline alone scored 3,129/3,130, with (56,90,437,617) rescued at 3/961 with clearance 71/961. The five small primes alone scored 46,366 of 50,080 reference roles. Following with the 961 grid produced 3,648 more verified times, leaving 66 abstentions across 23 lineups. All remaining reference roles have another runner of the same residue mod 961, so every 961-grid candidate necessarily fails. One-pass timings include terminal physical verification for each issued certificate and are descriptive. The lift examined 78,282 candidates, including 480 apiece for the 66 abstentions; all 3,648 accepted lift times then received 15 extra physical rechecks. No inference on universal conjecture or pooled population prevalence follows.
