# paper-bot

The simulator half of the repo. It reads recorded books and trades and plays a two-sided market maker against them. Paper only.

- `pmbot/rewards.py`: Polymarket's published reward formula, sampled once a minute, paid per UTC day with the $1 floor. Dilution from other makers is reported as a range because order ownership is not visible in the book.
- `pmbot/engine.py`: the paper engine. The pessimistic model fills us only when a trade prints strictly through our price. The optimistic model also lets touch trades eat the queue ahead of us. Both run on every replay.
- `pmbot/risk.py`: kill switches, queue-share cap, jump detector, inventory limits, resolution blackouts, and a halt when adverse selection exceeds rewards.
- `pmbot/ab.py`, `pmbot/verdict.py`: challenger runs on the same data and the go/no-go rule in `GO_NO_GO.md`.
- `strategy/*.md`: the strategy itself, as parameter blocks you can read and diff. `lessons.md` records what each change taught us.
- `scripts/`: replay, weekly review, health check, simulator audit.

Run the tests with `python3 -m pytest -q tests`.

The two fill models are two runs of the strategy, not two numbers on one path. With risk gates on, extra optimistic fills change inventory and halts, so the optimistic PnL is not guaranteed to be higher. Rewards are left out of the verdict.
