# Eighteen runners on a grid with one corner moved

**Proof candidate.** Choose positive integers \(p,q\). Use the speeds \(ip+jq\) for all index pairs in
\[
 F = \big(\{0,\ldots,5\}\times\{0,1,2\}\big)\setminus\{(5,2)\}\;\cup\;\{(6,2)\}.
\]
Assume these eighteen speeds are distinct and all runners start together. Each runner has a time when all seventeen others are at circular distance at least \(1/18\). The witness time may depend on the runner. Common speed scaling only rescales time, so take \(\gcd(p,q)=1\).

## Two phase coordinates

The clock phases are \((pt,qt)\) modulo 1. An index displacement \((a,b)\) from a selected runner has relative phase \(ax+by\) when the two clock phases are \((x,y)\). A perturbation of size at most \(r\) in both phase coordinates can decrease its distance from an integer by at most \((|a|+|b|)r\).

Every point \((x,y)\) of the unit two-torus is within maximum-coordinate distance \(1/[2(p+q)]\) of the clock orbit. To see this, choose a nearest integer \(k\) to \(qx-py\) and set \(u=(k-qx+py)/(p+q)\). Then \(X=x+u\) and \(Y=y-u\) obey \(qX-pY=k\) and \(|u|\le1/[2(p+q)]\). Choose integers \(A,B\) with \(qA-pB=k\) by Bézout. The time \(t=(X-A)/p\), taken modulo 1, gives the stated orbit point in both coordinates.

## Four phase targets

For a reference index \((i,j)\) check all seventeen displacement pairs \((a,b)=(k-i,\ell-j)\) with \((k,\ell)\in F\) distinct from the reference. The radius certified at target \(T=(x,y)\) is the minimum of
\[
  \frac{\lVert ax+by\rVert-1/18}{|a|+|b|},
\]
where double bars mean distance to the nearest integer. Each entry below is the smallest such radius over that group's references. All 306 rational inequalities can be replayed with the checker.

| Target | Reference indices | Minimum radius |
|---|---|---|
| \((2,9)/30\) | \((2,0),(2,1),(2,2),(3,0),(3,1),(3,2),(4,2)\) | \(1/90\) |
| \((1,9)/11\) | \((0,2),(1,2),(4,0),(5,0)\) | \(7/396\) |
| \((1,7)/15\) | \((0,1),(1,1),(4,1),(5,1)\) | \(1/90\) |
| \((1,2)/12\) | \((0,0),(1,0),(6,2)\) | \(1/72\) |

Every radius is at least \(1/90\). For \(p+q\ge45\) the closed orbit-approximation bound is at most \(1/90\), establishing the required weak inequality for each runner. Equality counts.

## Smaller clock parameters

For \(2\le p+q\le44\), enumerate all ordered positive coprime pairs, discard those producing coincident speeds, then check every remaining runner. For a rational time \(a/d\), a difference of speeds \(v\) has the required clearance exactly when \(18\min(s,d-s)\ge d\), where \(s=av\bmod d\).

The enumeration gives 595 valid parameter pairs and 10,710 reference roles. All have witnesses of denominator at most 34. The rows of the optional ledger are \([p,q,\text{reference speed},\text{time numerator},\text{time denominator}]\) in the checker's deterministic enumeration order.

```sh
python3 check_corner.py --ledger witnesses.jsonl
```

The ledger's SHA-256 is `6f6f33ae931de1524af0c4dbae7c2e49016a8b122a62f3248feba00c4c28382f`. Only the standard library is needed. The optional discovery script `phase_search.py` searches bounded-denominator rational targets. The proof uses only the four listed targets and exact checks and makes no optimality claim.

The statement concerns this specific index configuration. A general eighteen-speed input need not have its two-clock form. Literature priority is unestablished.
