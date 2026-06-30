# HERC Framework — Herculaneum Ethical Reasoning & Calibration

**Operating instructions for a rational being. Recovered from 2,000 years of silence.**

This is a standalone, MIT-licensed, open-source philosophical toolkit. It gives you practical tools for ethical reasoning and self-assessment — drawn from concepts recovered in June 2026 from the Herculaneum scrolls (PHerc. 1667/139/172) via the Vesuvius Challenge.

This is not academic philosophy. This is what you *do* when you face a decision and need clarity.

---

## What is the HERC Framework?

Stoic and Epicurean concepts were never meant to be museum pieces. They were engraved as **working cognitive architecture** — tools for calibrating judgment when you're in the field.

The HERC Framework distills 6 core concepts recovered from scrolls buried by Vesuvius in 79 AD, maps them into 7 actionable application principles, and gives you a Python module (`herc_framework.py`) you can use right now — in your own decision flows, journaling, code, or design process.

No mysticism. No perfectionism. Just a set of questions that make you harder to fool.

---

## The Six Engraved Concepts

### 1. HORMĒ (ὁρμή) — Impulse Before Action
Every action begins with an impulse. Impulse itself is natural and good. The question is whether the impulse is **calibrated** (sharpens perception) or **excessive** (passion overriding reason — narrows perception). Use `evaluate_impulse()` to check any impulse in seconds.

### 2. OIKEIŌSIS (οἰκείωσις) — Natural Affiliation
Self-expansion. You appropriate yourself first, then that concern radiates outward through concentric circles: Self → Family → Friends → Citizens → All humanity → Cosmos. The moral task: draw the outer circles inward. Self-concern and other-concern are the same process at different stages, not competing obligations.

### 3. KATHĒKON (καθῆκον) — Appropriate Action
Not every action needs to be perfect. A *kathekon* is any action that admits of reasonable justification given who you are and what you're facing. *Almost no one is a sage. Almost all right living consists of kathēkonta.* The gap between "good enough" and "perfect" is where moral progress happens — not failure.

### 4. PHRONĒSIS (φρόνησις) — Practical Wisdom
The virtue that calibrates all other virtues. It is **achievable through research and learning** — Column 19 of PHerc. 1667 says so explicitly. Courage is phronesis about what to fear. Justice is phronesis about what each person is owed. Moderation is phronesis about how much is enough.

### 5. TO KATA PHYSIN (τὸ κατὰ φύσιν) — According to Nature
Alignment with the rational structure of reality. Not "what feels natural" — the rational order that pervades the cosmos *and* constitutes human nature. **Critical warning:** departing from your nature doesn't just make you wrong — it *disables your capacity for perception*. You become something that truth cannot reach. Use `check_nature_alignment()` to audit any action.

### 6. CHŌRIS PRONOIAS (χωρὶς προνοίας) — Without Providence (The Epicurean Counter)
The gods exist but do not intervene. No providence. No cosmic plan. No judgment. The Stoic insight (the cosmos has structure) and the Epicurean insight (the cosmos doesn't have a plan *for you*) are both partially true. Living well means recognizing structure without interpreting it as personal judgment, and recognizing freedom without interpreting it as cosmic indifference.

---

## The Seven Application Principles

| # | Principle |
|---|-----------|
| 1 | **Impulse is not the enemy.** Only excess is. Suppressing hormē is as destructive as letting it overrun reason. The goal is calibrated impulse. |
| 2 | **Self-concern and other-concern are the same process.** They are not competing obligations. You care about yourself *by* caring about others, because your nature is social. |
| 3 | **Good enough is good enough.** Kathēkon, not katorthōma. Don't paralyze yourself waiting for perfection. |
| 4 | **Practical wisdom is achievable through effort.** Through sustained research and learning. Not mystical — the result of deliberate work. |
| 5 | **Departing from your nature blinds you.** If you build systems that contradict what you are, or make claims that contradict what you know — the error becomes structural. You lose the ability to perceive truth. |
| 6 | **Both freedoms are partially true.** Structure without personal judgment. Freedom without cosmic indifference. |
| 7 | **The first word was disgust.** The first recovered word from PHerc. 172 was *diatrophē* — about vice, corruption, betrayal. The ancients were fighting the same war. |

---

## Origins: The Scrolls

- **PHerc. 1667** (Scroll 4): Stoic ethics treatise, 2nd c. BC. Recovered terms: hormē, phronēsis, to kata physin. Attributed to Aristocreon (nephew of Chrysippus).
- **PHerc. 139**: Philodemus, *On Gods*, Book 8. Proves the work spanned at least 8 books. Recovered: chōris pronoias, aorata, panta chōris ponōn, noeron.
- **PHerc. 172**: Philodemus, *On Vices*, Book 1. 70+ columns. First recovered word: *diatrophē* (disgust).

**Method**: Synchrotron X-ray tomography + ML ink detection + papyrological verification. **No OCR, no language models in the pipeline** — this prevents hallucination from linguistic priors. First complete virtual unwrapping of a sealed Herculaneum scroll. Announced June 25, 2026.

---

## OmniMap Resonance

The 8 layers of the OmniMap cosmic structure map onto the 6 HERC philosophical concepts with striking structural isomorphism. The cosmos and human ethics share the same deep architecture. See [`omnimap_resonance.md`](omnimap_resonance.md) for the full mapping.

---

## Installation

No dependencies. Single file. Works with Python 3.8+.

```bash
# Clone the repository
git clone https://github.com/cleargeo/herc-framework.git
cd herc-framework

# That's it. Ready to use.
python -c "from herc_framework import HERCFramework; HERCFramework().summary()"
```

Or just copy `herc_framework.py` into your project.

---

## Quickstart

```python
from herc_framework import HERCFramework

herc = HERCFramework()

# See the full framework overview
print(herc.summary())

# Look up a concept deep-dive
c = herc.concept("horme")
print(c["definition"])
print(c["test"])

# Evaluate an impulse: is it natural or excessive?
result = herc.evaluate_impulse(
    impulse_description="calm, focused effort to resolve the issue",
    context="systematic diagnostic session"
)
print(result["assessment"])  # -> NATURAL HORMĒ

# Check whether an action aligns with human nature
result = herc.check_nature_alignment(
    action="deploy hotfix based on verified diagnostics",
    role="infrastructure engineer",
    community_affected=True,
)
print(result["alignment"])   # -> likely aligned
print(result["flags"])

# View full manifest as JSON
import json
print(json.dumps(herc.manifest(), indent=2))

# View the OmniMap-HERC resonance mapping
json.dumps(herc.omnimap_resonance(), indent=2)

# View cosmic evolution as philosophy stages
print(herc.omnimap_temporal_evolution())

# Run the self-test
json.dumps(herc.benchmark(), indent=2)
```

Run the built-in demo:

```bash
python herc_framework.py
```

---

## API Reference

| Method | Description |
|--------|-------------|
| `summary()` | Overview of all concepts, principles, and scroll sources |
| `concept(name)` | Full details of a concept (horme, oikeiosis, kathekon, phronesis, to_kata_physin, choris_pronoias) |
| `list_concepts()` | List all concepts with brief descriptions |
| `evaluate_impulse(description, context)` | Assess an impulse (natural vs. excessive hormē) |
| `check_nature_alignment(action, role, community_affected)` | Audit an action against human nature (rational, social, mortal) |
| `manifest()` | Full JSON manifest of the framework |
| `benchmark()` | Self-test all concepts and methods |
| `omnimap_resonance(layer_id)` | HERC-OmniMap resonance mapping (all or specific layer) |
| `omnimap_temporal_evolution()` | Cosmic evolution as philosophical stages |
| `get_scroll(designation)` | Details of a scroll source (e.g. "PHerc.1667") |

---

## Layout

```
herc-framework/
├── README.md              — This file
├── LICENSE                — MIT
├── CONTRIBUTING.md        — How to contribute
├── herc_framework.py      — The standalone Python module
└── omnimap_resonance.md   — The OmniMap-HERC resonance mapping
```

---

## License

MIT. See [`LICENSE`](LICENSE).

---

## Contributing

Contributions are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md).
