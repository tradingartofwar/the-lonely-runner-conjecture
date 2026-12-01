# Follow-up on fresh core 14, after the 64 comparisons were scored

The core is (1,15,43,50,55) with ordered guards 49 and 23. Both freely shifted ceilings are 3/7 at fractional core time 3/7 or its reflection. At that first formation the required shifts for exact equality are respectively 4/7 (equal increases) and 3/7 (opposite changes). Actual return shifts are (k+3/7)/q. Freeze the following all-large-q formulas before additional global checks.

Let e=1/q, a=(4q−3) modulo 7 and b=(3q−3) modulo 7, taking residues in 0..6. The predicted shortfalls below 3/7 are:

    plus:  min(55a/(78+e), 50(7−a)/(99+e))/(7q)
    minus: min(55b/(104+e), 55(7−b)/(78−e))/(7q)

The two terms refer to the two returns adjacent to the required shift. The coefficients use the runner at the limiting core edge and the guard that misses its allowed position. The intended proof covers all integer q>=100. For those q the winner is + on residues 0,2,4,6 and − on 1,3,5. Exact inheritance occurs only on residues 6 (+) and 1 (−). In particular, on consecutive residues 2 and 3 both changes fall short, but which one recovers more room reverses.

Run a separate global-clock check on both edits for integer q from 2 through 113 inclusive, plus 702 and 703. Report any discrepancies below 100 as well. The small-q calculation is an exploratory extension, with q=7 and 31 already seen. The proof is specific to these speeds.
