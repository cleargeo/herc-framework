# Contributing to HERC Framework

Thank you for your interest in contributing to HERC Framework. This project aims to arm people with practical tools for ethical reasoning and self-assessment.

## Philosophy

This is not an academic philosophy library. It is a **working toolkit** — operating instructions for rational beings. Contributions should feel like they belong in a field manual, not a lecture hall. Be concrete. Be actionable.

## How to Contribute

### Reporting Issues

- Open a GitHub issue describing the bug or feature.
- For impulse-evaluation heuristics improvements, describe the real-world scenario where the current tool gave the wrong signal.
- For nature-alignment check improvements, describe a departure pattern that was missed.

### Code Contributions

1. Fork the repository.
2. Create a feature branch: `git checkout -b my-improvement`
3. Make your changes. Keep the Python module standalone — no CVG-internal dependencies.
4. Add docstring updates for any new public methods.
5. Run the self-test: `python -c "from herc_framework import HERCFramework; print(HERCFramework().benchmark())"`
6. Commit with a clear, direct message.
7. Open a pull request.

### What We Accept

- **New concept mappings** for the OmniMap resonance (with evidence).
- **Improved heuristics** in `evaluate_impulse()` and `check_nature_alignment()`.
- **Scroll source corrections** from qualified papyrologists.
- **Documentation improvements** that make the framework more usable.
- **Translations** of concept material.
- **New test cases** and benchmarks.

### What We Don't Accept

- Dependencies that compromise the standalone nature of the module.
- Theoretical commentary that doesn't improve usability.
- Changes that make the framework more like academic philosophy software rather than a personal toolkit.

## Code Style

- Python 3.8+ compatible.
- No external runtime dependencies.
- Clear, direct documentation.
- Greek terms kept where they add precision; English always as fallback.

## License

By contributing, you agree that your contributions will be licensed under the MIT License (see LICENSE).

## Contact

Open an issue in this repository.
