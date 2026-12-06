# Historical price-series convention

For the first pilot, use daily Yahoo Finance history for WMT, TGT, HD, LOW, COST, AZO and SPY.

- Request `auto_adjust=False` and `actions=True`.
- Require both `Close` and `Adj Close`; never silently substitute raw Close.
- Use the `Adj Close` ratio from the first trading session on or after July 1, 2025 to the first trading session on or after July 1, 2026.
- Apply the same convention to SPY.
- Do not add dividend cash flows separately: Yahoo's adjusted close already incorporates dividend adjustments. Doing both would double-count dividends.
- Preserve the actual observed dates. If the first available observation is more than five calendar days after a requested date, fail rather than silently stretching the horizon.
- Record corporate-action data from the same response for audit, but do not reapply it to adjusted close.

This is a source convention, not a validation result. Yahoo is unofficial and can change or revise its data. The script must be run against all seven symbols and the resulting rows reviewed before any returns are published.
