# Two-clock and prime-grid research packet

The [three-page findings report](Lonely-Runner-Findings.pdf) summarizes the moved-corner family for 18 runners, two arbitrary speed changes for 19 runners, the two-newcomer diameter bound, and a frozen prediction tested on 50,080 reference roles. These family arguments are AI-assisted proof candidates awaiting independent mathematical review.

The [research note](Lonely-Runner-Research-Note.md) records the preceding stage, including the original rectangular family, a prime-grid test and a diameter bound of 4,830. The later [diameter argument](evidence/research/diameter/PROOF.md) raises the bound to 5,016 for the two newcomers.

The [evidence guide](evidence/README.md) links the arguments to their witnesses, controls, and replay commands. The accompanying ZIP mentioned in the PDF is available here as the unpacked `evidence/` directory. It includes the baseline source files used for the comparisons, their licenses, and the original trial ledger.

From this directory, verify the packet before rerunning any experiment that writes results.

```sh
(cd evidence && sha256sum -c SHA256SUMS)
```
