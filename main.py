#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt
(the harness path). If /output does not exist (local runs), it falls back
to output/entry.txt next to this script. Stdlib only, no network.
"""

from pathlib import Path

RECIPE = """ONE-PAN GOLDEN OMELETTE (serves 1)

You need: 3 large eggs, 1 tbsp butter, 2 tbsp milk, 1/8 tsp salt, pepper, 30 g Gruyere, 2 tbsp chives.

1. Whisk eggs, milk, salt and pepper for 20 seconds; a few white streaks are fine.
2. Melt the butter in a 20 cm non-stick pan over medium-low heat for 1 minute, until foaming.
3. Pour in eggs, wait 10 seconds, then stir gently for 30 seconds, pulling set edges to the centre.
4. Stop stirring, scatter cheese and chives on top and cook 45 seconds, until just glossy.
5. Fold in half, slide onto a plate, rest 30 seconds.

Variations: Miso-mushroom - saute 60 g mushrooms in butter 2 minutes, stir in 1 tsp white miso, add with the Gruyere. Spicy tomato-feta - cook 4 halved cherry tomatoes with chilli flakes 1 minute, add 30 g feta and basil.

Tips: 1. Medium-low heat only - high heat turns eggs rubbery fast. 2. Pull off the heat 10 seconds early; the eggs finish off the heat. 3. Don't over-whisk: lightly beaten eggs with milk stay soft and custardy.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    candidates = [Path("/output/entry.txt"),
                  Path(__file__).resolve().parent / "output" / "entry.txt"]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            print(f"wrote {target} ({len(text)} chars)")
            return
        except OSError as exc:  # pragma: no cover - fallback path
            last_error = exc
    raise SystemExit(f"could not write entry: {last_error}")


if __name__ == "__main__":
    main()
