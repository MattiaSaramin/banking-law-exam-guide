"""Illustrative own-funds check (art. 92 CRR, art. 129 CRD IV). Inputs are invented for teaching."""
cet1, at1, t2, trea = 50.0, 15.0, 20.0, 1000.0
t1 = cet1 + at1
own = t1 + t2
r = {"CET1 ratio": cet1/trea, "T1 ratio": t1/trea, "Total capital ratio": own/trea}
req = {"CET1 ratio": 0.045, "T1 ratio": 0.06, "Total capital ratio": 0.08}
for k in r:
    print(f"{k}: {r[k]*100:.2f}% vs minimum {req[k]*100:.1f}% -> {'met' if r[k]>=req[k] else 'BREACH'}")
ccb = 0.025
need = 0.045 + ccb
print(f"CET1 needed for minimum + conservation buffer: {need*100:.1f}% of TREA = {need*trea:.1f}")
print(f"CET1 held {cet1:.1f}; CET1 left for the buffer after 4.5% minimum: {cet1-0.045*trea:.1f} of {ccb*trea:.1f} required")
