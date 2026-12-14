# Color by role

## Choose the system

1. List existing brand constraints. Give the accent a concrete job. A pencil mark can identify a selected filter on a student site. In a store, reserve brand emphasis for purchasing and use product colors for variants. Avoid inventing brand history.
2. Map canvas, surface, heading, body, secondary text, brand, content, boundaries, and dividers to the project's CSS variables. Pair every fill with a tested foreground.
3. Keep the logo, navigation, and persistent selections stable. Scope a changing accent to the card, slide, or detail panel that owns it. Switch items and confirm the header and filters stay put. Pair status colors with text or icons.
4. Compare a row of real content. Derive variation from artwork, subject, or purpose. Avoid cycling through equally pale tints. Vary lightness and saturation where it makes items easier to distinguish.

## Worked example for a dark gallery

Use this palette when the brief calls for it. Carry the roles into other brands and reselect the hues.

| Role | Example |
| --- | --- |
| Canvas and preview surface | `#121A1D` and `#17191A` |
| Wordmark and featured title | `#F2E8D5` |
| Catalog headings and primary text | `#FAF6ED` |
| Secondary options | `#B1AFAA` |
| Brand mark and selection indicator | `#EFA428` |
| Rating and positive change | `#EFC689` and `#99CBB0` |
| Control edge and warmer outline | `#FFFFFF5C` and `#F7F4EB60` |
| Decorative divider | `#FFFFFF30` |
| Preview action text on tested accents | `#16191A` |

```css
:root {
  --brand: #efa428;
  --canvas: #121a1d;
  --ink: #faf6ed;
}
.filters [aria-pressed="true"] {
  color: var(--brand);
  text-decoration: underline;
}
.project {
  --accent: var(--brand);
  --on-accent: #16191a;
}
.project[data-theme="steel"] { --accent: #80abbc; }
.project[data-theme="moss"]  { --accent: #95ac7e; }
.project[data-theme="jade"]  { --accent: #55bea1; }
.project[data-theme="solar"] { --accent: #ff8124; }
.project .action {
  color: var(--on-accent);
  background: var(--accent);
}
```

On white, the same yellow has only 2.10:1 contrast. A darker relative like `#905800` reaches 5.86:1. Recheck light and dark themes separately. For arbitrary user colors, choose a tested foreground for each value or keep text on a known surface.

## Check the rendered pairs

Use computed foreground and background colors. From the skill folder, run [the checker](../scripts/contrast.py) with an opaque background followed by one or more CSS hex foregrounds.

```sh
python scripts/contrast.py "#121A1D" "#B1AFAA" "#FFFFFF5C" "#F7F4EB60"
```

The checker composites foreground alpha over a solid background. For images, gradients, and layered surfaces, inspect the lowest-contrast area behind the text. Check focus, selection, hover, and overlays separately. For faint edges, test opacity and device density before relying on hairlines.

[WCAG AA](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) requires 4.5:1 for normal text and 3:1 for large text. [AAA](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html) uses 7:1 and 4.5:1 respectively. [Necessary visual indicators](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) need 3:1 against adjacent colors. Exclude purely decorative rules. Report the measured pairs and conditions. Avoid site-wide compliance claims based on samples.
