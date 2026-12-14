# Web Design Craft

A design skill for Codex that starts with what a visitor needs to do. Use it for a full website, a single component, or a focused review of a design you already have.

**[Download the skill ZIP](https://github.com/BlazeShaper/web-design-craft/releases/latest/download/web-design-craft.zip)** · [Install](#install) · [Try a prompt](#try-a-prompt) · [Türkçe kurulum](#türkçe-kurulum)

![StudentHub gallery with a solar eclipse cover, a fixed amber brand mark, and project-specific accents](docs/showcase.png)

## Install

You can download and use this skill in your own projects. The [release ZIP](https://github.com/BlazeShaper/web-design-craft/releases/latest/download/web-design-craft.zip) contains just the skill, its eight guides, and an optional contrast checker. The screenshots stay in this repository.

1. Extract the ZIP once. Find the `web-design-craft` folder containing `SKILL.md`.
2. Copy that folder into one of the [Codex skill locations](https://developers.openai.com/codex/skills/). Keep the guides and scripts together.
3. Type `$web-design-craft` in Codex and add your request. If it doesn't appear, restart Codex.

| Scope | Final path |
| --- | --- |
| One project | `<project>/.agents/skills/web-design-craft/SKILL.md` |
| All projects on macOS or Linux | `~/.agents/skills/web-design-craft/SKILL.md` |
| All projects on Windows | `%USERPROFILE%\.agents\skills\web-design-craft\SKILL.md` |

Prefer the installer? Paste this into Codex.

```text
$skill-installer Install the skill at https://github.com/BlazeShaper/web-design-craft/tree/main/skills/web-design-craft
```

## Try a prompt

**Design a page around a decision**

> $web-design-craft Design a mobile booking page for a neighborhood ceramics studio. People need to compare dates, see what the price includes, and reserve a seat. Keep the existing wordmark.

**Review a palette without changing the layout**

> $web-design-craft Audit the light and dark themes of our store. Keep the brand color fixed when a shopper changes variants. Check text, focus rings, and translucent control borders. Show the measured pairs.

**Make previews feel deliberate**

> $web-design-craft Stop the catalog from opening a preview while I scroll. Show a small progress ring when the pointer settles. Keep clicks immediate and give touch users a visible way to open the preview.

## Inside the skill

The [entry point](skills/web-design-craft/SKILL.md) routes requests to small, independent guides. A label change can use the copy guide alone. A new site starts with layout, color, and type.

| Guide | Design decision |
| --- | --- |
| [Layout](skills/web-design-craft/references/layout.md) | What must fit on the first screen? |
| [Color](skills/web-design-craft/references/color.md) | Which colors stay fixed and which follow the content? |
| [Typography](skills/web-design-craft/references/type.md) | Which faces, weights, and widths suit the actual words? |
| [Copy](skills/web-design-craft/references/copy.md) | Can someone predict what a button will do? |
| [Previews](skills/web-design-craft/references/previews.md) | Is the visitor browsing, pausing, or opening a card? |
| [Scrolling](skills/web-design-craft/references/scrolling.md) | How should a spatial grid respond to a sudden reversal? |
| [Showcase](skills/web-design-craft/references/showcase.md) | Do the image, title, and action stay in sync during a drag? |
| [Discovery](skills/web-design-craft/references/discovery.md) | Does Back restore the exact filtered view? |

## One design, two kinds of color

In the StudentHub example, amber marks the current selection. Steel blue, moss, jade, and orange belong to individual projects. The brand stays recognizable as visitors move through the collection.

![Four-column curved catalog with project covers and an amber indicator under the selected layout](docs/catalog.png)

The curved grid is optional. A store can apply the same color logic to product swatches. An editorial site can keep a consistent masthead and let each feature carry its own artwork.

### Check a color pair

From the installed skill folder, run the optional [Python checker](skills/web-design-craft/scripts/contrast.py) with Python 3.9 or newer. It uses only the standard library. Give it an opaque background first, then one or more foreground colors.

```sh
python scripts/contrast.py "#121A1D" "#B1AFAA" "#FFFFFF5C"
```

| Foreground | Contrast | Interpretation |
| --- | ---: | --- |
| `#B1AFAA` | 8.04:1 | Passes AAA for normal text |
| `#FFFFFF5C` | 3.34:1 | Passes the 3:1 threshold for a necessary control edge |

The checker blends transparency over the supplied solid background. Check images, gradients, focus states, and the rest of the page separately. See the [WCAG references in the color guide](skills/web-design-craft/references/color.md#check-the-rendered-pairs).

## Türkçe kurulum

[ZIP dosyasını indir](https://github.com/BlazeShaper/web-design-craft/releases/latest/download/web-design-craft.zip) ve arşivi aç. İçinde `SKILL.md` bulunan `web-design-craft` klasörünü projenin `.agents/skills/` dizinine kopyala. Tüm projelerde kullanmak için yukarıdaki işletim sistemi yolunu seç. Codex’te beceriyi adıyla çağırıp Türkçe yazabilirsin.

> $web-design-craft Bir kitapçı için mobil öncelikli bir site tasarla. Raflar arasında gezerken marka rengi sabit kalsın. Kitap kapaklarının renklerini yalnızca kendi önizlemelerinde kullan.
