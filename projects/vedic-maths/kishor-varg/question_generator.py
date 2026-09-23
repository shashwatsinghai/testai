"""Random question engine for the Kishor Varg Maths Sprint page."""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from dataclasses import asdict, dataclass


TYPE_META = {
    "square3": ("चक्र 5 · वर्ग", 30, "number"),
    "sum_squares": ("चक्र 6 · दो वर्गों का योग", 30, "number"),
    "nikhilam3": ("चक्र 7 · निखिलम गुणा", 30, "number"),
    "triple2": ("चक्र 8 · ऊर्ध्वतिर्यग्भ्याम्", 30, "number"),
    "algebra": ("चक्र 9 · बीजगणितीय गुणा", 30, "polynomial"),
    "divisibility": ("चक्र 10 · विभाज्यता", 30, "verdict"),
    "multiply4": ("लिखित 1 · 4 अंक × 4 अंक", 60, "number"),
    "sqrt6": ("लिखित 2 · वर्गमूल", 60, "decimal"),
    "division": ("लिखित 3 · ध्वजांक भाग", 60, "decimal"),
}
DIVISORS = (19, 29, 39, 49, 59, 69, 79, 89, 99)


def final_divisibility_number(number: int, divisor: int) -> int:
    """Reduce a number by positive osculation until at most two digits remain."""
    osculator = (divisor + 1) // 10
    while number >= 100:
        number = number // 10 + osculator * (number % 10)
    return number


@dataclass(frozen=True)
class Question:
    type: str
    label: str
    time_limit: int
    answer_mode: str
    prompt: str
    answer: str
    display_answer: str
    format: str


def _signed(value: int) -> str:
    return f"+ {value}" if value >= 0 else f"- {abs(value)}"


def _binomial(a: int, b: int) -> str:
    prefix = "" if a == 1 else str(a)
    return f"({prefix}x {_signed(b)})"


def _question(kind: str, prompt: str, answer: str, display: str | None = None, fmt: str = "केवल अंतिम उत्तर लिखें।") -> Question:
    label, seconds, answer_mode = TYPE_META[kind]
    return Question(kind, label, seconds, answer_mode, prompt, answer, display or answer, fmt)


def generate_question(kind: str = "mixed", rng: random.Random | None = None) -> dict:
    rng = rng or random.SystemRandom()
    if kind == "mixed":
        kind = rng.choice(tuple(TYPE_META))
    if kind not in TYPE_META:
        raise ValueError(f"Unknown question type: {kind}")

    if kind == "square3":
        n = rng.randint(100, 999)
        result = n * n
        question = _question(kind, f"{n}² = ?", str(result))

    elif kind == "sum_squares":
        a, b = rng.randint(10, 99), rng.randint(10, 99)
        result = a * a + b * b
        question = _question(kind, f"{a}² + {b}² = ?", str(result))

    elif kind == "nikhilam3":
        values = [rng.randint(1001, 1010) for _ in range(3)]
        result = math.prod(values)
        question = _question(kind, f"{values[0]} × {values[1]} × {values[2]} = ?", str(result))

    elif kind == "triple2":
        make_number = lambda: rng.randint(1, 5) * 10 + rng.randint(0, 5)
        values = [make_number() for _ in range(3)]
        result = math.prod(values)
        question = _question(kind, f"{values[0]} × {values[1]} × {values[2]} = ?", str(result))

    elif kind == "algebra":
        non_zero = lambda: rng.randint(1, 5)
        constant = lambda: rng.choice(tuple(i for i in range(-5, 6) if i))
        a, b, c, d, e, f, g, h = non_zero(), constant(), non_zero(), constant(), non_zero(), constant(), non_zero(), constant()
        coef_a = a * c + e * g
        coef_b = a * d + b * c + e * h + f * g
        coef_c = b * d + f * h
        prompt = f"{_binomial(a,b)}{_binomial(c,d)} + {_binomial(e,f)}{_binomial(g,h)}"
        answer = f"{coef_a}x^2 {_signed(coef_b)}x {_signed(coef_c)}"
        display = f"{coef_a}x² {_signed(coef_b)}x {_signed(coef_c)}"
        question = _question(kind, prompt, answer, display, "पूरा सरल व्यंजक लिखें — जैसे 10x^2+4x-14 (x² भी मान्य)।")

    elif kind == "divisibility":
        divisor = rng.choice(DIVISORS)
        if rng.random() < 0.45:
            min_q = math.ceil(100000 / divisor)
            max_q = math.floor(999999 / divisor)
            number = rng.randint(min_q, max_q) * divisor
        else:
            number = rng.randint(100000, 999999)
        final_number = final_divisibility_number(number, divisor)
        decision = "विभाज्य" if final_number % divisor == 0 else "अविभाज्य"
        question = _question(
            kind,
            f"{number} की {divisor} से विभाज्यता जाँचिए",
            f"{final_number},{decision}",
            f"अंतिम संख्या {final_number} — {divisor} से {decision}",
            "अंतिम संख्या और निर्णय लिखें — जैसे 57,विभाज्य या 57,अविभाज्य।",
        )

    elif kind == "multiply4":
        a, b = rng.randint(1000, 9999), rng.randint(1000, 9999)
        question = _question(kind, f"{a} × {b} = ?", str(a * b))

    elif kind == "sqrt6":
        number = rng.randint(100000, 999999)
        while math.isqrt(number) ** 2 == number:
            number = rng.randint(100000, 999999)
        answer = f"{math.sqrt(number):.2f}"
        question = _question(kind, f"√{number} = ?", answer, fmt="दशमलव के दो स्थानों तक उत्तर लिखें।")

    else:  # division
        divisor = rng.randint(1, 9) * 10 + rng.randint(6, 9)
        dividend = rng.randint(100000, 999999)
        answer = f"{dividend / divisor:.2f}"
        question = _question(kind, f"{dividend} ÷ {divisor} = ?", answer, fmt="दशमलव के दो स्थानों तक उत्तर लिखें।")

    return asdict(question)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Generate random Kishor Varg maths questions")
    parser.add_argument("--type", default="mixed", choices=("mixed", *TYPE_META))
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    rng = random.Random(args.seed) if args.seed is not None else random.SystemRandom()
    questions = [generate_question(args.type, rng) for _ in range(max(1, args.count))]
    print(json.dumps(questions[0] if args.count == 1 else questions, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
