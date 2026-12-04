"""Fridge Raid Breakfast entry: write one recipe to /output/entry.txt.

The grader runs `python3 -P -s /bot/main.py` with no network, a read-only
repository at /bot, an empty writable /output, 1 CPU, 512 MB and 60 s.
The program is fully deterministic: it writes one fixed recipe text, so
two runs produce byte-identical output.
"""

import os
import stat

RECIPE = """Sunrise \u00c7\u0131lb\u0131r \u2014 Chilli-Butter Eggs on Garlicky Yogurt Toast
One pan, 10 minutes, 1 serving, ~32g protein. Runny yolks, cool garlicky yogurt, and smoky chilli butter on crisp toast \u2014 the breakfast that turns a grey lecture morning into a small holiday.

Ingredients:
- 2 eggs
- 150g Greek yogurt
- 1 thick slice of bread
- 1 small garlic clove, grated
- 25g butter
- 1 tsp chilli flakes
- 50g frozen spinach
- A pinch of salt

Steps:
1. Boil the kettle. Stir the yogurt with the garlic and a pinch of salt.
2. Melt the butter in a pan, stir in the chilli flakes, and spoon half aside.
3. Toast the bread in the pan until golden on both sides, then set aside.
4. Pour two mugs of boiling water into the pan, simmer, swirl, and poach the eggs for 3 minutes.
5. Lift the eggs out with a spoon, then wilt the spinach in the hot water for 30 seconds and drain.
6. Top the toast with yogurt, spinach, and eggs, then drizzle with the chilli butter."""


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Write straight to the destination path (never via a temp file the
    # grader cannot read) and make it readable by any user.
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
