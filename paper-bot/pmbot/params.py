"""Strategy = versioned markdown. Parameters live in ```params fenced blocks inside strategy/*.md.
Challengers are strategy/challengers/<name>.md containing only overridden keys."""
import ast, glob, os, re

DEFAULTS = dict(
    # quoting.md
    spread_frac=0.5, join_not_improve=True, requote_min_s=5.0, requote_tick_threshold=1, latency_ms=250,
    # sizing.md
    clip_shares=100.0, queue_share_cap=0.25, skew_coeff=0.00005, max_inv=200.0, global_max_inv=600.0,
    # market-selection.md
    mid_lo=0.15, mid_hi=0.85,
    # risk-limits.md
    toxic_threshold=0.015, toxic_cooldown_s=0.8, toxic_widen=1.5, toxic_window_s=600, toxic_halve_s=900,
    jump_bps=30.0, jump_min_ticks=2.0, jump_window_s=10.0, jump_freeze_s=60.0, stale_s=5.0,
    daily_loss_frac=0.02, deployed_capital=1000.0, pair_window_s=300.0,
    markout_horizons=(5, 300, 900, 1800), blackout_t4h_frac=0.25, blackout_t4h_s=4 * 3600, blackout_t1h_s=3600,
    markout_cooldown=True, epoch_tox_halt=True, epoch_tox_min_fills=5, flatten_at_t1h=True,
    sole_maker_mode='reduced', sole_size_frac=0.5, sole_spread_frac=0.75,
)
import ast, glob, os, re

_BLOCK = re.compile(r"```params[ \t]*\n(.*?)```", re.S)
# hard numeric ranges (lo, hi). Anything outside is a config error, never silently accepted.
RANGES = dict(spread_frac=(0.05, 1.0), requote_min_s=(0.0, 3600), requote_tick_threshold=(0, 20), latency_ms=(0, 5000),
              clip_shares=(1, 5000), queue_share_cap=(0.01, 1.0), skew_coeff=(0, 0.01), max_inv=(1, 5000), global_max_inv=(1, 20000),
              mid_lo=(0.10, 0.5), mid_hi=(0.5, 0.90), toxic_threshold=(0.001, 0.2), toxic_cooldown_s=(0, 600), toxic_widen=(1, 5),
              toxic_window_s=(1, 86400), toxic_halve_s=(0, 86400), jump_bps=(1, 1000), jump_min_ticks=(0.5, 20), jump_window_s=(1, 600),
              jump_freeze_s=(1, 86400), stale_s=(0.5, 600), daily_loss_frac=(0.001, 0.2), deployed_capital=(1, 1e7), pair_window_s=(1, 86400),
              blackout_t4h_frac=(0, 1), blackout_t4h_s=(3600, 86400), blackout_t1h_s=(600, 86400), epoch_tox_min_fills=(1, 1000),
              sole_size_frac=(0.1, 1.0), sole_spread_frac=(0.1, 1.0), deployed=(1, 1))
BOOLS = {k for k, v in DEFAULTS.items() if isinstance(v, bool)}
STRS = {'sole_maker_mode': ('off', 'reduced')}
# a challenger may only tune quoting/sizing keys. Risk gates are champion-only (a challenger must not win by switching safety off).
CHALLENGER_KEYS = {'spread_frac', 'join_not_improve', 'requote_min_s', 'requote_tick_threshold', 'clip_shares', 'queue_share_cap',
                   'skew_coeff', 'mid_lo', 'mid_hi', 'sole_maker_mode', 'sole_size_frac', 'sole_spread_frac'}
_TRUE = {'true', 'yes', 'on', '1'}; _FALSE = {'false', 'no', 'off', '0'}


def _coerce(k, v):
    if k in BOOLS:
        if isinstance(v, bool): return v
        if isinstance(v, str) and v.strip().lower() in _TRUE: return True
        if isinstance(v, str) and v.strip().lower() in _FALSE: return False
        raise ValueError(f'{k}: not a bool: {v!r}')
    if k in STRS:
        if v not in STRS[k]: raise ValueError(f'{k}: must be one of {STRS[k]}, got {v!r}')
        return v
    if k == 'markout_horizons':
        if not (isinstance(v, (tuple, list)) and all(isinstance(x, (int, float)) and x > 0 for x in v)): raise ValueError('markout_horizons')
        return tuple(sorted(v))
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError(f'{k}: not a number: {v!r}')
    lo, hi = RANGES.get(k, (-1e18, 1e18))
    if not (lo <= v <= hi): raise ValueError(f'{k}={v} outside [{lo},{hi}]')
    return v


def parse_md(text, name='?'):
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    if re.search(r"```param(?!s)", text):
        raise ValueError(f'{name}: fence tag must be exactly ```params')
    out = {}
    for blk in _BLOCK.findall(text):
        for line in blk.splitlines():
            line = line.split('#', 1)[0].strip()
            if not line: continue
            if '=' not in line: raise ValueError(f'{name}: bad line {line!r}')
            k, v = [x.strip() for x in line.split('=', 1)]
            if k in out: raise ValueError(f'{name}: duplicate key {k}')
            try: val = ast.literal_eval(v)
            except Exception: val = v
            out[k] = val
    return out


def load(strategy_dir, challenger=None):
    p = dict(DEFAULTS); seen = {}
    for f in sorted(glob.glob(os.path.join(strategy_dir, '*.md'))):
        d = parse_md(open(f, newline='').read(), os.path.basename(f))
        for k in d:
            if k in seen: raise ValueError(f'duplicate key {k} in {seen[k]} and {f}')
            seen[k] = f
        p.update(d)
    if challenger:
        f = os.path.join(strategy_dir, 'challengers', challenger + '.md')
        d = parse_md(open(f, newline='').read(), challenger)
        if not d: raise ValueError(f'challenger {challenger} parsed ZERO keys (it would silently equal the champion)')
        bad = set(d) - CHALLENGER_KEYS
        if bad: raise ValueError(f'challenger {challenger} may not override {sorted(bad)}')
        p.update(d)
    unknown = set(p) - set(DEFAULTS)
    if unknown: raise KeyError(f'unknown params in markdown: {sorted(unknown)}')
    return {k: _coerce(k, v) for k, v in p.items()}
