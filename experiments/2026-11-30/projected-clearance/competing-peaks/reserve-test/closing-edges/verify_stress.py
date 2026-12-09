"""Check abstentions and revised forecasts using the full-period clock."""
from fractions import Fraction as Q
from verify_edges import contacts, exact_peak, nums, pack, read, verify_trial, write


def verify():
    result = []
    for r in read('stress-predictions.csv'):
        base,s = nums(r['base']),int(r['addition'])
        first,call = verify_trial(base,s,Q(r['d']))
        assert pack(first)==r['positive'] and not call
        old = contacts(base,s,Q(r['old_trial']))
        assert not verify_trial(base,s,Q(r['old_trial']))[1]
        new = verify_trial(base,s,Q(r['trial']))[1]
        assert pack(new)==r['call']
        peak = exact_peak((*base,s))
        hits = contacts(base,s,peak)
        assert hits and all(l==u for _,l,u in hits)
        winners = sorted({i for i,l,u in hits})
        assert not new or new==winners
        result.append(dict(number=r['number'],base=r['base'],addition=s,peak=peak,
                           times=pack(l for _,l,_ in hits),winners=pack(winners),
                           old_trial_empty=int(not old),new_call=pack(new)))
    write('stress-checked.csv',result)
    print('Certified:',sum(bool(r['new_call']) for r in result),'of',len(result))


if __name__=='__main__':
    verify()
