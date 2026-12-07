# Go / no-go (paper)
Bar: PESSIMISTIC-bound trading PnL > 0 after adverse selection, on real recorded data, >= 14 days, >= 100 fills, quoted >= 20% of samples.
Verdict is computed by pmbot/verdict.py. Possible outputs: NO_VERDICT_INSUFFICIENT_DATA, GO_CANDIDATE, NO_GO.

- Rewards are NOT in the verdict. At paper size ($50/day pool, tiny share) they are ~$0.1 per 12h and the $1/day payout floor forfeits them.
  Any profit claim rests on spread capture net of adverse selection. Reward estimates are reported as a RANGE (pooled vs per-level-split dilution), neither a strict bound.
- The bounds PESS/OPT are two runs of the strategy, not two numbers on one path: with risk gates on, extra OPT fills change inventory and halts,
  so OPT >= PESS in PnL is NOT guaranteed (it IS guaranteed in fill count only with risk off; tested in sim_audit). Never call PESS "the lower bound on PnL"; call it "the pessimistic fill model".
- Settlement: PnL is also shown if all inventory settles YES / NO / 50-50. Disputed or proposed resolution stands the market down.
- Always print fills and quoted fraction next to PnL.
Status 12:40 7 Dec: only ~12 minutes of real data exist. VERDICT: NO_VERDICT_INSUFFICIENT_DATA. No profit claim is allowed.
