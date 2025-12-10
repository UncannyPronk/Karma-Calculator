#!/usr/bin/env python3
"""
Karma Calculator CLI
- First half: action-based questions (causes you create)
- Second half: experience-based questions (effects you face)
- Computes a normalized karmic score and gives an interpretation.

Usage:
    python karma_calculator.py
"""

from textwrap import fill

# Questions and scoring.
# Each question: {"text": str, "options": [("label", "option text", score), ...]}
# Scores are higher for more meritorious/positive karmic values.
QUESTIONS = [
    # Part I: Action-based (1-10)
    {"text": "1) When you help others, what most often motivates you?",
     "options": [("A", "Pure compassion, without expectation", 3),
                 ("B", "Desire for appreciation or recognition", 2),
                 ("C", "Fear of guilt or social pressure", 1),
                 ("D", "Rarely help unless it benefits me directly", 0)]},

    {"text": "2) How often do you speak truth, even when inconvenient?",
     "options": [("A", "Almost always, unless silence is wiser", 3),
                 ("B", "Often, but sometimes compromise to avoid conflict", 2),
                 ("C", "Occasionally; I exaggerate or hide things frequently", 1),
                 ("D", "Truth is secondary if I gain advantage", 0)]},

    {"text": "3) How do you respond when angry?",
     "options": [("A", "I pause, reflect, and avoid harming others", 3),
                 ("B", "I raise my voice but avoid serious harm", 2),
                 ("C", "I say hurtful things impulsively", 1),
                 ("D", "I intentionally try to damage or punish others", 0)]},

    {"text": "4) Which best describes your relationship with money?",
     "options": [("A", "Earn honestly, share generously", 3),
                 ("B", "Earn honestly but rarely share", 2),
                 ("C", "Sometimes cut ethical corners to get ahead", 1),
                 ("D", "Use any means necessary; results matter more than ethics", 0)]},

    {"text": "5) How do you approach responsibilities (dharma)?",
     "options": [("A", "Perform duties with commitment and integrity", 3),
                 ("B", "Perform them adequately, but reluctantly", 2),
                 ("C", "Avoid duties when possible", 1),
                 ("D", "Ignore duties unless forced", 0)]},

    {"text": "6) How do you treat those who have no power over you?",
     "options": [("A", "With the same respect as anyone", 3),
                 ("B", "With basic politeness", 2),
                 ("C", "Sometimes dismissively", 1),
                 ("D", "Often exploitively or harshly", 0)]},

    {"text": "7) Which describes your self-discipline?",
     "options": [("A", "Strong; I regulate desires mindfully", 3),
                 ("B", "Moderate; I control myself when needed", 2),
                 ("C", "Weak; I often give in to impulses", 1),
                 ("D", "Little to no restraint", 0)]},

    {"text": "8) How do you approach charity or community service?",
     "options": [("A", "Regularly contribute time or resources", 3),
                 ("B", "Contribute occasionally", 2),
                 ("C", "Contribute rarely", 1),
                 ("D", "Do not contribute at all", 0)]},

    {"text": "9) When wronged, how do you respond?",
     "options": [("A", "Forgive quickly and sincerely", 3),
                 ("B", "Forgive eventually, but with some difficulty", 2),
                 ("C", "Hold grudges for long periods", 1),
                 ("D", "Seek revenge whenever possible", 0)]},

    {"text": "10) Which statement describes your introspection habits?",
     "options": [("A", "Regular meditation, reflection, or spiritual study", 3),
                 ("B", "Occasional reflection", 2),
                 ("C", "Rarely reflect", 1),
                 ("D", "Avoid inner reflection entirely", 0)]},

    # Part II: Experience-based (11-20) -- higher score -> more positive outcomes
    {"text": "11) How stable is your life overall (work, home, relationships)?",
     "options": [("A", "Very stable and harmonious", 3),
                 ("B", "Mostly stable with occasional disruptions", 2),
                 ("C", "Frequently unstable", 1),
                 ("D", "Chaotic, with constant upheavals", 0)]},

    {"text": "12) How strong is your personal support network?",
     "options": [("A", "Strong; people genuinely care for and trust me", 3),
                 ("B", "Moderate; a few dependable relationships", 2),
                 ("C", "Weak; relationships often strain or fail", 1),
                 ("D", "Isolated; I struggle with meaningful connections", 0)]},

    {"text": "13) How do financial/material circumstances appear in your life?",
     "options": [("A", "Generally abundant and secure", 3),
                 ("B", "Adequate; sometimes tight but manageable", 2),
                 ("C", "Often lacking; frequent financial stress", 1),
                 ("D", "Severe struggle; chronic scarcity", 0)]},

    {"text": "14) How would you describe your general health?",
     "options": [("A", "Strong and consistent", 3),
                 ("B", "Average; occasional issues", 2),
                 ("C", "Frequent health challenges", 1),
                 ("D", "Chronic or serious ongoing issues", 0)]},

    {"text": "15) How often do you experience inner peace vs. turmoil?",
     "options": [("A", "Deep peace is common", 3),
                 ("B", "Balance of peace and stress", 2),
                 ("C", "Frequent anxiety or inner conflict", 1),
                 ("D", "Persistent emotional suffering", 0)]},

    {"text": "16) Do your efforts usually succeed?",
     "options": [("A", "Yes; results often align with effort", 3),
                 ("B", "Mixed results; some successes, some failures", 2),
                 ("C", "Often face obstacles despite effort", 1),
                 ("D", "Repeated failure or blockage", 0)]},

    {"text": "17) How often do helpful opportunities or people appear in your life?",
     "options": [("A", "Frequently and unexpectedly", 3),
                 ("B", "Occasionally", 2),
                 ("C", "Rarely", 1),
                 ("D", "Almost never", 0)]},

    {"text": "18) What has been your relationship with hardship?",
     "options": [("A", "Hardships rare and manageable", 3),
                 ("B", "Some difficult periods", 2),
                 ("C", "Many significant hardships", 1),
                 ("D", "Major lifelong hardships", 0)]},

    {"text": "19) How are you typically treated by others socially?",
     "options": [("A", "With respect and goodwill", 3),
                 ("B", "Neutral/variable", 2),
                 ("C", "Often dismissed or underestimated", 1),
                 ("D", "Frequently disrespected or mistreated", 0)]},

    {"text": "20) How clear is your sense of life purpose or direction?",
     "options": [("A", "Very clear; strong guiding purpose", 3),
                 ("B", "Moderately clear", 2),
                 ("C", "Often confused or uncertain", 1),
                 ("D", "Feel lost or directionless", 0)]},
]

INTERPRETATIONS = [
    # Each interpretation defines (min_percent_inclusive, max_percent_inclusive, title, message)
    (90, 100, "Karmically Sattvic — Excellent",
     "Your actions and outcomes align strongly with dharma and goodness. "
     "Continue with humility and continued selfless service; maintain spiritual discipline."),
    (70, 89, "Karmically Favorable — Good",
     "You have a solid foundation of good action and fortunate outcomes. "
     "Deepen your inner practice and generosity to sustain and grow this merit."),
    (45, 69, "Mixed Karma — Balanced",
     "Your life shows a mixture of merit and challenges. "
     "Review actions where you compromise ethics, cultivate forgiveness, and undertake steady practice."),
    (20, 44, "Karmic Imbalance — Challenging",
     "You face notable obstacles and patterns that suggest karmic friction. "
     "Honest self-examination, consistent ethical repairs (seva, dana, truthfulness), and penance-like corrective actions can help."),
    (0, 19, "Karmically Burdened — Heavy",
     "Your pattern indicates persistent difficulties and choices that create suffering. "
     "Seek sincere reform: selfless service, disciplined practice, honest restitution when possible, and guidance from a wise teacher.")
]

def prompt_choice(q):
    """Prompt the user for a choice for a question dict."""
    print()
    print(fill(q["text"], width=78))
    for label, text, _score in q["options"]:
        print(f"  {label}) {text}")
    valid = {label.upper(): score for label, _t, score in q["options"]}
    while True:
        choice = input("Choose A/B/C/D (or Q to quit): ").strip().upper()
        if choice == "Q":
            print("Quitting. No score will be saved.")
            raise SystemExit(0)
        if choice in valid:
            return valid[choice]
        print("Invalid choice. Enter A, B, C, or D.")

def compute_and_report(scores):
    """Compute normalized score and print results."""
    total_score = sum(scores)
    max_score = len(scores) * 3  # each question max 3
    percent = round((total_score / max_score) * 100)
    # Find interpretation
    interp = next((t for mn, mx, title, t in [(mn, mx, title, msg) for mn, mx, title, msg in INTERPRETATIONS] if mn <= percent <= mx), None)
    title = next((title for mn, mx, title, msg in INTERPRETATIONS if mn <= percent <= mx), "Result")
    message = next((msg for mn, mx, title, msg in INTERPRETATIONS if mn <= percent <= mx), "")
    # Breakdown: actions vs experiences
    actions_scores = scores[:10]
    experiences_scores = scores[10:]
    actions_pct = round(sum(actions_scores) / (10 * 3) * 100)
    experiences_pct = round(sum(experiences_scores) / (10 * 3) * 100)

    print("\n" + "="*70)
    print(f"KARMIC SCORE: {total_score}/{max_score}   ({percent}%)")
    print(f"Profile: {title}")
    print()
    print(fill(message, width=78))
    print("\nBreakdown:")
    print(f"  Actions (causes)    : {sum(actions_scores)}/30   ({actions_pct}%)")
    print(f"  Experiences (effects): {sum(experiences_scores)}/30   ({experiences_pct}%)")
    print("="*70)
    print("\nRecommended next steps (scripture-inspired guidance):")
    # Tailor suggestions based on score bands (simplified)
    if percent >= 90:
        suggestions = [
            "Continue selfless service (seva) and humility.",
            "Share knowledge and mentor others; avoid pride.",
            "Sustain daily contemplative practice (meditation/japa)."
        ]
    elif percent >= 70:
        suggestions = [
            "Increase consistent spiritual disciplines (short daily practice).",
            "Practice conscious giving (dāna) and truthfulness.",
            "Reflect on places where intention sometimes slips and correct them."
        ]
    elif percent >= 45:
        suggestions = [
            "Identify 2-3 habitual actions that cause friction and actively change them.",
            "Practice forgiveness and restitution where appropriate.",
            "Begin a modest daily reflection or meditation habit."
        ]
    elif percent >= 20:
        suggestions = [
            "Undertake concrete corrective acts — genuine apologies, restitution, service.",
            "Seek counsel from a trusted mentor or wise elder.",
            "Adopt a simple daily discipline: short meditation, a vow to speak truth, or charitable practice."
        ]
    else:
        suggestions = [
            "Begin with small, regular reforms: one honest action daily, one act of service weekly.",
            "Consider guidance from a counsellor or spiritual teacher for sustained change.",
            "Cultivate surrender to duty (dharma), not to short-term gains; make amends where possible."
        ]

    for s in suggestions:
        print(f"  - {s}")

def main():
    print("="*70)
    print("KARMA CALCULATOR (scripture-inspired CLI)")
    print("Answer honestly. First 10 questions = your actions (cause).")
    print("Next 10 questions = your life experiences (possible effects).")
    print("Enter Q at any prompt to quit.")
    print("="*70)

    scores = []
    try:
        for q in QUESTIONS:
            score = prompt_choice(q)
            scores.append(score)
    except SystemExit:
        return

    compute_and_report(scores)

if __name__ == "__main__":
    main()
