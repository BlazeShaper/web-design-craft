"""WCAG contrast for solid sRGB backgrounds and CSS hex foregrounds."""
import argparse
import re


def rgba(value):
    digits = value.removeprefix("#")
    if len(digits) not in (3, 4, 6, 8) or not re.fullmatch("[0-9a-fA-F]+", digits):
        raise argparse.ArgumentTypeError(f"Invalid CSS hex color {value!r}")
    if len(digits) <= 4:
        digits = "".join(c * 2 for c in digits)
    if len(digits) == 6:
        digits += "ff"
    return tuple(c / 255 for c in bytes.fromhex(digits))


def luminance(rgb):
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return sum(v * weight for v, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(background, foreground):
    alpha = foreground[3]
    rgb = [f * alpha + b * (1 - alpha) for f, b in zip(foreground[:3], background[:3])]
    low, high = sorted([luminance(background[:3]), luminance(rgb)])
    return (high + 0.05) / (low + 0.05)


def main():
    parser = argparse.ArgumentParser(description="Check an opaque background against one or more foreground colors in CSS hex notation.")
    parser.add_argument("background", type=rgba)
    parser.add_argument("foreground", type=rgba, nargs="+")
    args = parser.parse_args()
    if args.background[3] != 1:
        parser.error("Background must be opaque.")
    for fg in args.foreground:
        ratio = contrast(args.background, fg)
        normal = "AAA" if ratio >= 7 else "AA" if ratio >= 4.5 else "fail"
        large = "AAA" if ratio >= 4.5 else "AA" if ratio >= 3 else "fail"
        control = "pass" if ratio >= 3 else "fail"
        color = "#" + bytes(round(c * 255) for c in fg[:3 if fg[3] == 1 else 4]).hex().upper()
        print(f"{color}  {ratio:.3f}:1  | normal {normal} | large {large} | required indicator {control}")


if __name__ == "__main__":
    main()
