# A family suggested by the seventh-speed result

Post-panel development. For each q>=6 at clearance 1/(2q), use q local speeds, one slow clock a and q-1 faster clocks. Name two nearly slow clocks B,C, two fast clocks H,G, and r=q-5 middle clocks D1,...,Dr. Forecast both greedy words, in order, on adjacent slow safe intervals:

    H B G D1 ... Dr C H
    G B D1 ... Dr H C G

This puts H at position q-2, exactly the minimum predicted by the return inequality. The proposed driver is that the D clocks' required coverage on lap two is the same middle interval as on lap one, translated by -s in coordinates relative to the slow gap, s=(q-1)/(q+1). Their ideal blocking width p=1-s/q exceeds the spacing l=q/(q+1) by w=1/(q(q+1)).

For a reproducible strict perturbation set t=1/(100 q^5). Let P_B=1-t, P_C=1-2t, P_H=s+2t, P_G=s+t and P_Di=p-it. Prescribe first-gap exits x_H=s, x_G=q+s-q*P_G, x_B=1+s-2t, x_C=q*s+3*q*t, x_Di=1+2*s+i*l+w/2. Each clock's exits are x+k*q*P, and its open bands extend P to the left. Test q=8,9,16,32,64 as new sizes, with q=6,7 controls. Check actual latest-exit order, both closed gaps, and exact equality on failure. Failure at any size would refute the displayed fixed formula. A universal claim requires an algebraic proof. Separate arbitrary phases from integer common-start physical examples.
