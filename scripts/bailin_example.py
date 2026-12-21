"""Recompute the bail-in example of crisis management.pptx slide 25 (image).
Balance sheet before: assets 100; secured 28, deposits 50, senior 10, subordinated 4, equity 8.
Loss on assets: 9. Target after resolution (slide, step 4): equity 9."""
assets, loss = 100, 9
liab = {"secured": 28, "deposits": 50, "senior": 10, "subordinated": 4}
equity = 8
assert assets == sum(liab.values()) + equity, "opening balance sheet must balance"

# Step 1-2: write-down in the loss-taking ladder (equity, then subordinated, then senior)
remaining = loss
written = {}
for k in ["equity", "subordinated", "senior"]:
    amt = equity if k == "equity" else liab[k]
    w = min(amt, remaining)
    written[k] = w
    remaining -= w
    if k == "equity":
        equity -= w
    else:
        liab[k] -= w
assert remaining == 0
print("Step 2 write-down:", written, "| equity left", equity, "| sub left", liab["subordinated"])

# Step 3: recapitalise to target equity 9 by converting subordinated first, then senior
target = 9
need = target - equity
conv = {}
for k in ["subordinated", "senior"]:
    c = min(liab[k], need)
    conv[k] = c
    liab[k] -= c
    need -= c
equity = target
print("Step 3 conversion:", conv)
assets_after = assets - loss
print("Step 4: assets", assets_after, "| liabilities", liab, "| equity", equity)
assert assets_after == sum(liab.values()) + equity
print("check: balance sheet balances:", assets_after, "=", sum(liab.values()) + equity)
