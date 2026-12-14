"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = """FORMULA: Studio e-commerce photo of [PRODUCT: material+color+shape], 1:1, centered, 70% of frame. Lighting: [LIGHTING: softbox direction + shadow]. Background: [BACKGROUND: color + surface]. Camera: [ANGLE: height + turn], [LENS: mm + f-stop]. Style: [STYLE: mood + finish]. Sharp label, true colors, soft contact shadow; no hands, text, props, or glare hiding details.

EXAMPLE: Studio e-commerce photo of a frosted amber glass serum dropper bottle, 1:1, centered, 70% of frame. Lighting: large softbox upper-left, gentle falloff. Background: warm beige seamless backdrop, matte stone. Camera: eye-level, 15-degree turn, 85mm, f/8. Style: clean premium skincare, natural gloss. Sharp label, true colors, soft contact shadow; no hands, text, props, or glare hiding details."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
