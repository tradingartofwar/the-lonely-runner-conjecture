"""Try every middle permutation at the two additional frozen sizes."""
from itertools import permutations
from forecast import emit
from clocks import status

def panel():
    for q,m,h,g in [(8,'def','g','h'),(9,'defg','h','i')]:
        first=h+'b'+g+m+'c'+h
        for seq in permutations(m):
            order=''.join(seq);second=g+'b'+order+h+'c'+g
            overlap=status(first,second)
            greedy=status(first,second,True) if overlap=='sat' else overlap
            assert {overlap,greedy}<={'sat','unsat'}
            yield dict(q=q,first=first,second=second,forecast='sat' if order==m else 'unsat',
                       overlap_chain=overlap,latest_exit=greedy)

if __name__=='__main__':emit(panel())
