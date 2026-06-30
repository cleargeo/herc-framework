#!/usr/bin/env python3
"""
HERC Framework — Herculaneum Philosophical Framework
=====================================================
Core Stoic and Epicurean concepts recovered from the Vesuvius scrolls
(PHerc. 1667/139/172), engraved as working cognitive architecture.

Six Engraved Concepts:
  1. Hormē (ὁρμή) — Impulse Before Action
  2. Oikeiōsis (οἰκείωσις) — Natural Affiliation
  3. Kathēkon (καθῆκον) — Appropriate Action
  4. Phronēsis (φρόνησις) — Practical Wisdom
  5. To Kata Physin (τὸ κατὰ φύσιν) — According to Nature
  6. Chōris Pronoias (χωρὶς προνοίας) — Without Providence

Usage:
    from herc_framework import HERCFramework
    herc = HERCFramework()
    herc.summary()
    herc.concept("horme")
    herc.evaluate_impulse(impulse, context)
    herc.check_nature_alignment(action, role)
"""

import json
import time
from typing import Dict, List, Optional, Any


# ═══════════════════════════════════════════════════════════
# THE SIX ENGRAVED CONCEPTS
# ═══════════════════════════════════════════════════════════

CONCEPTS = {
    "horme": {
        "greek": "ὁρμή",
        "english": "Impulse Before Action",
        "definition": "The drive to act. Every action begins with hormē. It is natural, necessary, and good.",
        "critical_distinction": {
            "natural": "Impulse calibrated by reason — perception sharpens, action is focused",
            "excessive": "Passion overriding reason — same faculty, mistaken calibration — perception narrows",
        },
        "test": "Is perception narrowing or sharpening? Narrowing = excess. Sharpening = natural hormē.",
        "scroll_source": "PHerc. 1667, Column 15: 'impulses exist by nature...there will be that which lacks nothing...completes in every respect'",
        "domain": "ethics",
        "school": "Stoic",
    },
    "oikeiosis": {
        "greek": "οἰκείωσις",
        "english": "Natural Affiliation / Making Something Your Own",
        "definition": "The process by which a being appropriates itself, then expands that appropriation outward through concentric circles of concern.",
        "stages": [
            "Self-preservation — every creature starts here; not selfishness but foundation",
            "Social expansion — for humans, self-preservation ALREADY requires others; the social is constitutive",
            "Cosmic affiliation — recognition of shared rational nature in all humans, then the cosmos",
        ],
        "circles": ["Self", "Family", "Friends", "Citizens", "All humanity", "Cosmos"],
        "critical_insight": "Self-concern BECOMES other-concern through reason. They are the same process at different stages, not competing obligations.",
        "scroll_source": "Background Stoic doctrine (attested via Stobaeus/Hierocles); interpretive framework for PHerc. 1667 themes",
        "domain": "ethics",
        "school": "Stoic",
    },
    "kathekon": {
        "greek": "καθῆκον",
        "english": "Appropriate Action",
        "definition": "An action that admits of reasonable justification given who you are and what situation you're in.",
        "levels": {
            "common_kathekonta": "Actions available to everyone — imperfect but justified",
            "katorthomata": "Actions with full rational perfection, springing from virtue — only sage achieves",
        },
        "liberating_truth": "Almost no one is a sage. Almost all right living consists of kathekonta. The framework demands reasonableness, not perfection.",
        "scroll_source": "PHerc. 1667, Column 19: 'accomplishing the appropriate actions as they do'",
        "domain": "ethics",
        "school": "Stoic",
    },
    "phronesis": {
        "greek": "φρόνησις",
        "english": "Practical Wisdom",
        "definition": "The virtue that calibrates all other virtues. Not theoretical — the capacity to determine what action is appropriate in THIS specific situation.",
        "claim": "Phronesis is ACHIEVABLE through sustained research and learning. Moral progress is not mystical — it's the result of deliberate effort.",
        "unity_of_virtues": {
            "courage": "Phronesis about what to fear and what to face",
            "justice": "Phronesis about what each person is owed",
            "moderation": "Phronesis about how much is enough",
        },
        "scroll_source": "PHerc. 1667, Column 19: 'possessing the same practical wisdom'",
        "domain": "ethics",
        "school": "Stoic",
    },
    "to_kata_physin": {
        "greek": "τὸ κατὰ φύσιν",
        "english": "According to Nature",
        "definition": "Alignment with the rational structure of reality. Not 'what feels natural' — the rational order that pervades the cosmos AND constitutes human nature.",
        "ontological_claim": "Departing from your nature doesn't just make you wrong — it DISABLES YOUR CAPACITY FOR PERCEPTION. You become something truth cannot reach.",
        "human_nature_means": {
            "rational": "Living according to reason IS living according to your nature",
            "social": "Living in community IS living according to your nature",
            "mortal": "Accepting mortality IS living according to your nature",
        },
        "departure_signs": [
            "Treating preferred indifferents (wealth, reputation, status) as genuine goods",
            "Letting excessive impulse override reason",
            "Isolating from community and calling it self-sufficiency",
            "Claiming certainty where there is none, or ignorance where there is knowledge",
        ],
        "scroll_source": "PHerc. 1667, Column 17: 'we will not grasp it, if in some way we depart from ourselves and from our own nature'",
        "domain": "ethics",
        "school": "Stoic",
    },
    "choris_pronoias": {
        "greek": "χωρὶς προνοίας",
        "english": "Without Providence (The Epicurean Counter)",
        "definition": "The Epicurean position: the gods exist but do not intervene in the cosmos. No providence. No cosmic plan. No judgment.",
        "two_freedoms": {
            "Stoic": "Freedom WITHIN constraint — your assent is your own; you choose how to respond",
            "Epicurean": "Freedom FROM constraint — no one is watching; nothing governs your choices",
        },
        "shared_diagnosis": "Both schools diagnose the same disease: humans making themselves unable to see clearly.",
        "recovery": "Clear perception. The path differs; the clarity is the same.",
        "scroll_source": "PHerc. 139: chōris pronoias, aorata, panta chōris ponōn, noeron",
        "domain": "theology",
        "school": "Epicurean",
    },
}


# ═══════════════════════════════════════════════════════════
# SEVEN APPLICATION PRINCIPLES
# ═══════════════════════════════════════════════════════════

PRINCIPLES = [
    {
        "number": 1,
        "name": "Impulse Is Not the Enemy",
        "principle": "Only excess corrupts. Suppressing hormē is as destructive as letting it overrun reason. The goal is calibrated impulse — action guided by reason but powered by natural drive.",
    },
    {
        "number": 2,
        "name": "Self-Concern and Other-Concern Are the Same Process",
        "principle": "They are not competing obligations. Oikeiōsis expands, it doesn't switch. You care about yourself BY caring about others, because your nature is social.",
    },
    {
        "number": 3,
        "name": "Good Enough Is Good Enough",
        "principle": "Kathēkon, not katorthōma. Act with reasonable justification given your circumstances. The gap between them is where moral progress happens — not moral failure.",
    },
    {
        "number": 4,
        "name": "Practical Wisdom Is Achievable Through Effort",
        "principle": "Column 19 says so explicitly. Through research and learning, you can possess the same phronesis as the wise. Sustained, deliberate work.",
    },
    {
        "number": 5,
        "name": "Departing from Your Nature Blinds You",
        "principle": "If you build systems that contradict what you are, or make claims that contradict what you know — you don't just make mistakes. You lose the capacity to perceive truth. The error becomes structural.",
    },
    {
        "number": 6,
        "name": "Both Freedoms Are Partially True",
        "principle": "The cosmos has structure (Stoic). The cosmos does not have a plan for you specifically (Epicurean). Living well means recognizing structure without interpreting it as personal judgment, and freedom without interpreting it as cosmic indifference.",
    },
    {
        "number": 7,
        "name": "The First Word Was Disgust",
        "principle": "The first word recovered from PHerc. 172 was diatrophē — disgust — about vice, not wisdom. (The very first word from any sealed scroll was porphyras — 'purple' — from the 2023 Grand Prize.) The ancients were fighting the same war: corruption, deception, systems that betray their purpose.",
    },
]


# ═══════════════════════════════════════════════════════════
# SCROLL SOURCE DATA
# ═══════════════════════════════════════════════════════════

SCROLL_SOURCES = {
    "PHerc_1667": {
        "designation": "PHerc. 1667 (Scroll 4)",
        "content": "Stoic ethics treatise, 2nd c. BC (possibly late 3rd c.)",
        "columns": "~22 columns, ~1.4m papyrus, ~860 cm2 writing surface",
        "key_figure": "Aristocreon (nephew/disciple of Chrysippus)",
        "recovered_terms": ["hormē", "phronēsis", "to kata physin"],
        "title_author": "Neither recoverable (likely in lost upper portion; outer layers destroyed by 19th-c and 1969/1980s unwrapping attempts)",
        "school": "Stoic",
        "method": "Synchrotron X-ray tomography + ML ink detection + papyrological verification",
    },
    "PHerc_139": {
        "designation": "PHerc. 139",
        "content": "Philodemus, On Gods, Book 8",
        "discovery": "Proves work spanned at least 8 books (only Book 1 previously known, in PHerc. 26)",
        "recovered_terms": ["chōris pronoias", "aorata", "to kata physin", "panta chōris ponōn", "noeron"],
        "school": "Epicurean",
        "method": "Enhanced ink signal + papyrological verification",
    },
    "PHerc_172": {
        "designation": "PHerc. 172 (Bodleian Libraries, Oxford)",
        "content": "Philodemus, On Vices, Book 1",
        "columns": "70+ columns",
        "first_word": "diatrophē (disgust)",
        "school": "Epicurean",
        "method": "Virtual unwrapping + ML ink detection",
    },
}

METHODOLOGY = {
    "scanning": "Phase-contrast X-ray microtomography, BM18 beamline, ESRF (Grenoble)",
    "voxel_size": "2.4 μm isotropic",
    "ink_detection": "ML trained on fragment-derived supervision (no OCR, no language models — prevents hallucination)",
    "verification": "Eight qualified papyrologists reviewed every column",
    "collaboration": "National Library of Naples 'Vittorio Emanuele III'",
    "announced": "June 25, 2026",
    "data_license": "CC-BY-NC 4.0",
    "code": "github.com/ScrollPrize/villa",
}


# ═══════════════════════════════════════════════════════════
# HERC FRAMEWORK CLASS
# ═══════════════════════════════════════════════════════════

class HERCFramework:
    """
    The Herculaneum Philosophical Framework — operating instructions
    for a rational being, recovered from 2,000 years of silence.
    """

    def __init__(self):
        self.concepts = CONCEPTS
        self.principles = PRINCIPLES
        self.scrolls = SCROLL_SOURCES
        self.methodology = METHODOLOGY

    def summary(self) -> str:
        """Return formatted summary of the HERC Framework."""
        lines = []
        lines.append("=" * 60)
        lines.append("  HERC FRAMEWORK — Herculaneum Philosophical Architecture")
        lines.append("=" * 60)
        lines.append(f"  Concepts:    {len(self.concepts)}")
        lines.append(f"  Principles:  {len(self.principles)}")
        lines.append(f"  Scroll Sources: {len(self.scrolls)}")
        lines.append(f"  Method:      No OCR, no language models in pipeline")
        lines.append(f"  Announced:   {self.methodology['announced']}")
        lines.append("")
        for name, info in self.concepts.items():
            lines.append(f"  ● {name:18s} {info['greek']:16s} {info['english']}")
        lines.append("")
        lines.append("=" * 60)
        return "\n".join(lines)

    def concept(self, name: str) -> Dict:
        """Get full details of a specific concept by name (lowercase English key)."""
        return self.concepts.get(name.lower(), {"error": f"Unknown concept: {name}. Available: {list(self.concepts.keys())}"})

    def list_concepts(self) -> List[Dict]:
        """List all concepts with brief descriptions."""
        return [
            {
                "name": name,
                "greek": info["greek"],
                "english": info["english"],
                "school": info["school"],
                "domain": info["domain"],
            }
            for name, info in self.concepts.items()
        ]

    def evaluate_impulse(self, impulse_description: str, context: str) -> Dict:
        """
        Evaluate an impulse using the hormē framework.

        Natural hormē: sharpens perception. Excessive hormē: narrows it.

        This is a heuristic evaluation based on linguistic signal detection.
        The final test is perceptual clarity — does the impulse sharpen
        or narrow your perception?
        """
        narrowing_signals = [
            "urgent", "immediately", "can't wait", "must react",
            "overwhelming", "panic", "rage", "obsessed",
            "can't think", "no time", "emergency",
        ]
        sharpening_signals = [
            "focused", "clear", "calm", "deliberate",
            "reasoned", "measured", "steady", "sustained",
        ]
        combined = (impulse_description + " " + context).lower()

        narrowing_count = sum(1 for s in narrowing_signals if s in combined)
        sharpening_count = sum(1 for s in sharpening_signals if s in combined)

        if narrowing_count > sharpening_count:
            assessment = "LIKELY EXCESSIVE HORMĒ — Perception appears narrowed; recommend pausing before action"
        elif sharpening_count > narrowing_count:
            assessment = "LIKELY NATURAL HORMĒ — Perception appears sharpened; impulse is calibrated by reason"
        else:
            assessment = "AMBIGUOUS — Apply the test: is perception narrowing or sharpening?"

        return {
            "impulse": impulse_description,
            "context": context,
            "narrowing_signals": narrowing_count,
            "sharpening_signals": sharpening_count,
            "assessment": assessment,
            "principle": "Natural hormē sharpens perception; excessive hormē narrows it. The test is perceptual clarity.",
            "scroll_source": "PHerc. 1667, Col. 15 + Chrysippus via Galen (SVF)",
        }

    def check_nature_alignment(self, action: str, role: str = "agent", community_affected: bool = None) -> Dict:
        """
        Check whether an action aligns with human nature.

        A human is (by nature) rational, social, and mortal.
        Departures from nature disable the capacity for perception.

        Parameters:
            action:           The proposed action (free text)
            role:             The actor's role/identity (string)
            community_affected: Whether the action affects others (bool or None)

        Returns a dict with alignment status and flagged departure signals.
        """
        flags = []
        alignment = "likely aligned"

        # Check: is the action isolating?
        if community_affected is False:
            flags.append("⚠ Action appears to isolate from community — human nature is social (oikeiōsis)")
            alignment = "potential departure"

        # Check: is reason being overridden?
        reason_override_signals = ["despite evidence", "ignoring", "feel strongly anyway", "intuition over data"]
        for signal in reason_override_signals:
            if signal.lower() in action.lower():
                flags.append(f"⚠ Possible reason override detected: '{signal}' — check for excessive hormē")
                alignment = "potential departure"

        # Check: is certainty claimed where none exists?
        certainty_signals = ["definitely", "guaranteed", "100%", "impossible to be wrong", "undeniable"]
        for signal in certainty_signals:
            if signal.lower() in action.lower():
                flags.append(f"⚠ Certainty claim detected: '{signal}' — check whether evidence warrants this level of confidence")
                if alignment == "likely aligned":
                    alignment = "caution"

        if not flags:
            flags.append("✓ No departure signals detected")

        return {
            "action": action,
            "role": role,
            "alignment": alignment,
            "flags": flags,
            "principle": "Departing from your nature disables perception. The signs are: treating indifferents as goods, letting impulse override reason, isolating from community, claiming false certainty.",
            "scroll_source": "PHerc. 1667, Col. 17",
        }

    def manifest(self) -> Dict:
        """Return full manifest of the HERC Framework."""
        return {
            "title": "HERC Framework — Herculaneum Philosophical Architecture",
            "version": "1.0.0",
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "concepts": len(self.concepts),
            "principles": len(self.principles),
            "scroll_sources": list(self.scrolls.keys()),
            "methodology": self.methodology,
            "all_concepts": self.list_concepts(),
        }

    def benchmark(self) -> Dict:
        """Run a quick self-test of all concepts and core methods."""
        results = {}
        for name in self.concepts:
            c = self.concepts[name]
            results[name] = {
                "loaded": True,
                "has_definition": "definition" in c,
                "has_scroll_source": "scroll_source" in c,
                "school": c.get("school", "unknown"),
                "domain": c.get("domain", "unknown"),
            }

        # Test evaluate_impulse — excessive scenario
        test_impulse = self.evaluate_impulse(
            "urgent emergency must react immediately no time",
            "system is down"
        )
        # Test check_nature_alignment — departure scenario
        test_alignment = self.check_nature_alignment(
            "deploying fix despite no evidence it works",
            "infrastructure engineer",
            community_affected=False,
        )

        return {
            "framework": "herc",
            "version": "1.0.0",
            "concepts_tested": len(results),
            "all_loaded": all(r["loaded"] for r in results.values()),
            "impulse_eval": test_impulse["assessment"],
            "alignment_check": test_alignment["alignment"],
            "details": results,
        }

    def get_scroll(self, designation: str) -> Dict:
        """Get details of a specific scroll source by designation (e.g. 'PHerc.1667')."""
        key = designation.replace(".", "_").replace(" ", "_")
        return self.scrolls.get(key, {"error": f"Unknown scroll: {designation}. Available: {list(self.scrolls.keys())}"})

    # ═══════════════════════════════════════════════════════════
    # OMNIMAP-HERC RESONANCE DATA
    # ═══════════════════════════════════════════════════════════

    OMNIMAP_HERC_MAP = {
        "l0_cmb": {
            "concept": "to_kata_physin",
            "greek": "τὸ κατὰ φύσιν",
            "resonance": "CMB = cosmos in its most kata physin state. Near-uniformity (1:100,000) is rational order at cosmic scale.",
            "anchor": "Alpha (CMB Dipole, PERMANENT, weight 0.999)",
        },
        "l1_dark_matter": {
            "concept": "choris_pronoias",
            "greek": "χωρὶς προνοίας",
            "resonance": "Dark matter = Epicurean theology made physical. Exists, structures everything, does not intervene. Structure without providence.",
            "paradox": "Most Stoic (rational, structural) AND most Epicurean (invisible, indifferent) thing in the cosmos.",
        },
        "l2_filaments": {
            "concept": "oikeiosis",
            "greek": "οἰκείωσις",
            "resonance": "Cosmic web = Hierocles' circles at largest scale. Self-preservation (collapse) -> social (clusters) -> cosmic affiliation (web).",
        },
        "l3_nodes": {
            "concept": "kathekon",
            "greek": "καθῆκον",
            "resonance": "Nodes = matter's kathekon. Small node ≠ failure. Appropriate structure given circumstances. Good enough is good enough.",
        },
        "l4_galaxies": {
            "concept": "phronesis",
            "greek": "φρόνησις",
            "resonance": "Galaxies = phronesis of the cosmos. Each is context-dependent calibration. Same principle, different structures. Unity of virtues = unity of galactic morphologies.",
        },
        "l5_reionization": {
            "concept": "horme",
            "greek": "ὁρμή",
            "resonance": "First light = cosmic horme. Violent but calibrated. Destruction of neutral gas served natural purpose. Natural horme can be violent.",
        },
        "l6_21cm": {
            "concept": "to_kata_physin (diagnostic)",
            "greek": "departure diagnostic",
            "resonance": "21cm signal = map of departure from nature. Strong signal = still kata physin. Vanished = something intervened. Diagnostic for cosmic error.",
        },
        "l_gold": {
            "concept": "SIX CONCEPTS (Σ Triple-Point)",
            "greek": "Σ",
            "resonance": "Gold Layer = negentropy atlas. Where Stoic (rational order) and Epicurean (blind law) insights are simultaneously true.",
        },
    }

    OMNIMAP_TEMPORAL_PHILOSOPHY = [
        {"slice": "z=1100",          "name": "Surface of Last Scattering", "herc_stage": "Pre-impulse — cosmos still kata physin",                  "oikeiosis_circle": "Self (undifferentiated plasma)"},
        {"slice": "z=20-10",         "name": "Cosmic Dawn",                  "herc_stage": "Horme awakening — first stars ignite",                "oikeiosis_circle": "Self-preservation emerges"},
        {"slice": "z=10-6",          "name": "Reionization",                 "herc_stage": "Natural horme in action — violence and creation",     "oikeiosis_circle": "Family (local group formation)"},
        {"slice": "z=6-3",           "name": "Galaxy Assembly",              "herc_stage": "Kathekon — galaxies form appropriate structures",      "oikeiosis_circle": "Friends (cluster membership)"},
        {"slice": "z=3-1",           "name": "Web Maturation",               "herc_stage": "Phronesis — calibrated diversity of structures",      "oikeiosis_circle": "Citizens (supercluster identity)"},
        {"slice": "z=1-0.5",         "name": "Web Refinement",               "herc_stage": "Oikeiosis expands — web connections strengthen",      "oikeiosis_circle": "All humanity (cosmic web connectivity)"},
        {"slice": "z=0.5-0",         "name": "Present Expansion",            "herc_stage": "Integration — gold layer, both freedoms true",        "oikeiosis_circle": "Cosmos (universal affiliation)"},
    ]

    def omnimap_resonance(self, layer_id: str = None) -> Dict:
        """
        Get the HERC-OmniMap resonance mapping.

        Parameters:
            layer_id: Optional specific layer (e.g. "l0_cmb").
                       If None, returns all layers and temporal evolution data.

        The 8 OmniMap layers map to 6 HERC concepts because the cosmos
        and human ethics share the same deep structure.
        """
        if layer_id:
            mapping = self.OMNIMAP_HERC_MAP.get(layer_id)
            if not mapping:
                return {"error": f"Unknown layer: {layer_id}. Available: {list(self.OMNIMAP_HERC_MAP.keys())}"}
            # Try to match base concept for enrichment
            base_key = mapping["concept"].split("(")[0].split("_")[0].lower()
            concept_data = self.concepts.get(base_key, {})
            return {
                "layer": layer_id,
                "herc_concept": mapping["concept"],
                "greek": mapping["greek"],
                "resonance": mapping["resonance"],
                "concept_definition": concept_data.get("definition", "See README or herc_framework.concepts for full concept data"),
            }
        else:
            return {
                "meta_principle": "The scrolls and the stars tell the same story from different scales. The 8 OmniMap layers map to 6 HERC concepts because cosmos and ethics share the same deep structure.",
                "layers": {k: {"concept": v["concept"], "greek": v["greek"], "resonance": v["resonance"]} for k, v in self.OMNIMAP_HERC_MAP.items()},
                "temporal_evolution": self.OMNIMAP_TEMPORAL_PHILOSOPHY,
            }

    def omnimap_temporal_evolution(self) -> str:
        """Return formatted temporal-evolution-as-philosophy table."""
        lines = []
        lines.append("=" * 70)
        lines.append("  OMNIMAP TEMPORAL SLICES AS HERC PHILOSOPHICAL STAGES")
        lines.append("=" * 70)
        for s in self.OMNIMAP_TEMPORAL_PHILOSOPHY:
            lines.append(f"  {s['slice']:10s}  {s['name']:25s}")
            lines.append(f"             HERC: {s['herc_stage']}")
            lines.append(f"             Circle: {s['oikeiosis_circle']}")
            lines.append("")
        lines.append("=" * 70)
        lines.append("  Meta: Cosmic evolution IS the progression of oikeiosis.")
        lines.append("  The universe went through the same stages a rational being does.")
        lines.append("=" * 70)
        return "\n".join(lines)


# ═══════════════════════════════════════════════════════════
# DEMO
# ═══════════════════════════════════════════════════════════

def run_demo():
    """Run a demonstration of the HERC Framework."""
    herc = HERCFramework()

    print(herc.summary())
    print()

    print("─" * 60)
    print("  CONCEPT: HORMĒ (Impulse Before Action)")
    print("─" * 60)
    c = herc.concept("horme")
    print(f"  Greek:     {c['greek']}")
    print(f"  English:   {c['english']}")
    print(f"  Definition: {c['definition']}")
    print(f"  Test:       {c['test']}")
    print()

    print("─" * 60)
    print("  IMPULSE EVALUATION DEMO")
    print("─" * 60)

    # Test 1: Likely natural
    result = herc.evaluate_impulse(
        "focused and calm effort to resolve the issue",
        "systematic debug session"
    )
    print(f"  Input:     'focused and calm effort to resolve the issue'")
    print(f"  Assessment: {result['assessment']}")
    print()

    # Test 2: Likely excessive
    result = herc.evaluate_impulse(
        "urgent must react immediately no time to think",
        "emergency"
    )
    print(f"  Input:     'urgent must react immediately no time to think'")
    print(f"  Assessment: {result['assessment']}")
    print()

    print("─" * 60)
    print("  NATURE ALIGNMENT CHECK DEMO")
    print("─" * 60)

    result = herc.check_nature_alignment(
        "deploy hotfix based on verified diagnostics",
        "infrastructure engineer",
        community_affected=True,
    )
    print(f"  Action:     {result['action']}")
    print(f"  Alignment:  {result['alignment']}")
    print(f"  Flags:      {result['flags']}")
    print()

    print("─" * 60)
    print("  BENCHMARK")
    print("─" * 60)
    bench = herc.benchmark()
    print(f"  Concepts tested: {bench['concepts_tested']}")
    print(f"  All loaded:      {bench['all_loaded']}")
    print(f"  Impulse eval:    {bench['impulse_eval']}")
    print(f"  Alignment check: {bench['alignment_check']}")
    print()

    print("─" * 60)
    print("  OMNIMAP RESONANCE (all layers)")
    print("─" * 60)
    omni = herc.omnimap_resonance()
    for layer_id, data in omni["layers"].items():
        print(f"  {layer_id}: {data['concept']} — {data['greek']}")
    print()

    print(herc.omnimap_temporal_evolution())


if __name__ == "__main__":
    run_demo()
