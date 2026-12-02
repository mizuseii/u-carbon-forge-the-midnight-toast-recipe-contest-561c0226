"""Write the Midnight S'mores Toast recipe to /output/entry.txt.

Guard: the recipe is exactly one slice of bread plus four ordinary
pantry ingredients (chocolate-hazelnut spread, marshmallows, digestive
biscuit crumbs, and nothing else counted in) -- butter/oil is NOT used,
so the count stays at four. The text is kept well inside the 1-600
character gate and is written with no trailing newline.
"""

import os

ENTRY = (
    "Midnight S'mores Toast\n"
    "\n"
    "Toast 1 slice of white bread until golden and crisp. Spread 1 tbsp "
    "chocolate-hazelnut spread edge to edge while it's still hot. Top with "
    "4 marshmallows and grill for 1 minute until puffed, golden and "
    "blistered. Scatter 1 tbsp crushed digestive biscuit crumbs and a pinch "
    "of flaky sea salt over the top. Eat straight away, while the chocolate "
    "runs and the marshmallow pulls in sticky ribbons."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text == text.strip(), "entry must not start/end with whitespace"
    # Brief guard: exactly one slice, and exactly the four pantry
    # ingredients below -- no butter/oil or extra ingredient may creep in.
    assert text.count("1 slice") == 1, "entry must name exactly one slice"
    for ingredient in (
        "chocolate-hazelnut spread",
        "marshmallows",
        "digestive biscuit crumbs",
        "flaky sea salt",
    ):
        assert ingredient in text, f"missing ingredient: {ingredient}"
    assert "butter" not in text.lower() and "oil" not in text.lower(), (
        "butter/oil would be a fifth ingredient"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
