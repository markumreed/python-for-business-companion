"""Contrast ratios for the book's chart colors, by WCAG 2.2's definitions."""


def relative_luminance(hex_color: str) -> float:
    """WCAG's relative luminance of an sRGB color written as #rrggbb."""
    channels = []
    for i in (1, 3, 5):
        c = int(hex_color[i : i + 2], 16) / 255
        channels.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    r, g, b = channels
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(a: str, b: str) -> float:
    """(L1 + 0.05) / (L2 + 0.05), with L1 the lighter color's luminance."""
    high, low = sorted([relative_luminance(a), relative_luminance(b)], reverse=True)
    return (high + 0.05) / (low + 0.05)


colors = {"blue": "#257de0", "orange": "#f47230", "green": "#00b894"}
for name, color in colors.items():
    print(f"{name:<7} on white {contrast_ratio(color, '#ffffff'):.2f}:1")
print(f"blue on orange {contrast_ratio(colors['blue'], colors['orange']):.2f}:1")
print(f"black on white {contrast_ratio('#000000', '#ffffff'):.2f}:1")
