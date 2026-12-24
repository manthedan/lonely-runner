# Wave 68D · Seven speeds with two half starts

**THM_W68D_DEFECT1_SEVEN is AUDITED.** For seven distinct positive integer speeds, five zero starts, one half start and one arbitrary real start give clearance at least 1/8 after any common time translation. No restriction on height or valuations remains.

The single half in the task already follows from audited THM_W58E_ONE_SEVEN. The seven-speed part of OPEN_W67E_FINITE_DEFECT asks for **two** halves. The new argument treats this stronger case, then applies the audited one-coordinate fold. The eight-speed part remains open. The depth cutoff 44 in Wave 67E concerns eight speeds.

## How the reduction works

Start with the audited shallow exclusion. When a stationary speed is divisible by 64, use sixteenth translations, signed slopes and reflected phase boxes. Four light rows need only two multipliers. With five, every missed box forces an unusually small phase difference. A measure estimate and 12 exact pair checks let the two heavy speeds pass while excluding that difference. Nine of the 12 have measure strictly below the cutoff and three attain it.

With six light rows and one heavy H, five exceptional patterns disappear by projecting the surviving boxes onto whole odd grids. The remaining patterns force a signed light difference Δ divisible by 8H. Denominators involving the full odd part of H are essential to this deduction in the proof. At time 1/(8H)+1/(2|Δ|) the two opposite-start rows coincide, and a final reflected test clears all cases. This bypasses enumeration through height 28⁶.

## Replay and assurance

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here. The standalone integer replay checks 32,768 four-light boxes, 812 five-light exceptions, 10,508 possible reflected pairs with a removed slope eight, and 5 projection plus 23 collision patterns without slope eight. The numbered proof supplies the universal reductions. The delta does not change the status of any existing graph card.
