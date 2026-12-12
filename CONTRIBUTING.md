# Contributing

Thanks for improving the portfolio.

## Structure

- Keep domain-specific notebooks, data, and dependencies inside their `sectors/` directory.
- Put cross-sector validation and automation in `tools/` and `.github/workflows/`.
- Update the relevant model card when data, features, estimators, metrics, or intended use changes.

## Pull-request checklist

- [ ] Notebook JSON is valid and opens successfully.
- [ ] Data provenance and licensing are documented.
- [ ] Train/validation leakage has been considered.
- [ ] Random seeds and environment dependencies are recorded.
- [ ] Generated outputs do not contain personal or confidential data.
- [ ] Metrics are reported with limitations, not as production guarantees.
- [ ] Medical or other high-stakes claims are avoided unless independently supported.

For significant changes, open an issue first and explain the problem, proposed design, validation plan, and affected sector.
