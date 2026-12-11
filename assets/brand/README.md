# AquaSOT brand identity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="svg/lockup/lockup-horizontal-dark.svg">
  <img alt="AquaSOT" src="svg/lockup/lockup-horizontal-light.svg" height="72">
</picture>

The visual identity of AquaSOT: mark, wordmark, palette, typefaces, and
usage rules. Every file here is hand-made and committed.

## Idea

The mark draws the geometry the project is about: a wide forward-looking
sonar fan (FLS, 120 to 160 deg in practice) encloses the narrow RGB camera
cone (60 to 70 deg), and the target bracket sits where the two overlap.
Cyan always means RGB; amber always means sonar.

### Mark ("Twin Fan")

Geometry in a 64 x 64 unit box:

| Element | Definition |
|---|---|
| Sensor origin (apex) | (32, 49) |
| Sonar fan | 130 deg wedge, radius 34, fill at 20% opacity, solid rim stroke 2.2 |
| Range rings | radius 34/3 and 2*34/3, stroke 1.4 at 75% opacity |
| RGB cone | 65 deg wedge, radius 34, solid fill |
| Target bracket | 11 x 11 corner bracket centered at (32, 27), stroke 2.4, cut out of the cone (transparent) |

Simplified mark (below 24 px, favicon): no range rings, solid fan, and the
bracket becomes a solid 10 x 10 square cut-out.

### Wordmark ("W1")

`Aqua` in Sora SemiBold (600), tracking -0.02 em; `SOT` in IBM Plex Mono
SemiBold (600), colored with the RGB color, 0.04 em after `Aqua`. Keep the
mixed case: it matches the repository and package name.

Horizontal lockup: the mark box is 1.5 x the wordmark font size, the gap is
0.42 em, and the mark's visual center aligns with the wordmark's cap-height
center. Stacked lockup: the mark box is 2.5 x the font size, centered above
the wordmark with a 0.4 em gap.

## Elements

| Path | Size | Contents |
| --- | --- | --- |
| `svg/mark/mark-{light,dark}.svg` | 64 x 64 | The mark alone, no text |
| `svg/mark/mark-simple-{light,dark}.svg` | 64 x 64 | Simplified mark, below 24 px |
| `svg/wordmark/wordmark-{light,dark}.svg` | 379 x 98 | The name alone, outlined to paths (footers, slides) |
| `svg/lockup/lockup-horizontal-{light,dark}.svg` | 536 x 114 | Mark beside the name |
| `svg/lockup/lockup-stacked-{light,dark}.svg` | 308 x 197 | Mark above the name, for square spaces |
| `svg/icon/favicon.svg` | 64 x 64 | Simplified mark; follows the browser color scheme (`adaptive`) |
| `svg/icon/app-icon-dark.svg` | 512 x 512 | Mark on an Abyss tile, for avatars (for example Hugging Face) |
| `svg/social/social-preview-dark.svg` | 1280 x 640 | Link preview card |
| `png/icon/favicon.ico`, `favicon-16.png`, `favicon-32.png` | 16, 32, 48 | Raster favicon: simplified mark on a rounded Abyss tile, for hosts without SVG icons |
| `png/icon/app-icon-dark-512.png` | 512 x 512 | Raster of the app icon |
| `png/social/social-preview-dark.png` | 1280 x 640 | GitHub social preview upload |

Renditions: `light` is for light backgrounds and `dark` for dark ones; the
name describes the background, not the artwork's own tone.

The README header images, `.github/assets/banner-{light,dark}.svg`, are
copies of the horizontal lockups, kept there by the repository docs
convention; change both copies together.

## Usage

- **README header**: the horizontal lockup. Use the stacked lockup where
  the space is close to square.
- **Clear space**: keep at least one quarter of the mark width free around
  the mark.
- **Minimum size**: 24 px for the full mark; below that, use the
  simplified mark.
- **Color**: do not stretch, rotate, or recolor the mark, and never swap
  the two modality colors. Apply the same cyan for RGB, amber for sonar
  mapping in paper figures and plots, so either modality reads the same
  everywhere.
- **Background**: do not place the mark on busy images or gradients; use
  Abyss, white, or a plain theme background.

## Color

| Token | Hex | Role |
|---|---|---|
| Abyss | `#06141F` | Dark background |
| Trench | `#0C2231` | Dark panel |
| Foam | `#E8F4F5` | Text on dark |
| Ink | `#0B1D2A` | Text on light |
| Biolume | `#3FE0D0` | RGB, on dark |
| Tide | `#0A7C86` | RGB, on light |
| Ping | `#FFB547` | Sonar, on dark |
| Ping deep | `#C77700` | Sonar graphics on light |
| Ping text | `#9A5B00` | Sonar text on light |

By background:

| Role | Light background | Dark background |
| --- | --- | --- |
| RGB (primary) | Tide `#0A7C86` | Biolume `#3FE0D0` |
| Sonar (accent) | Ping deep `#C77700`, text Ping text `#9A5B00` | Ping `#FFB547` |
| Text | Ink `#0B1D2A` | Foam `#E8F4F5` |

Contrast (WCAG): Biolume on Abyss 11.3:1, Ping on Abyss 10.6:1, Foam on
Abyss 16.6:1, Tide on white 5.0:1, Ping text on white 5.4:1. Ping deep on
white is 3.5:1: use it for graphics and large text only.

## Typography

| Role | Family |
|---|---|
| Display and wordmark | Sora |
| Body | IBM Plex Sans |
| Data, code, metrics | IBM Plex Mono |

All three are under the SIL Open Font License 1.1. The SVG assets contain
outlined glyphs only, so they render without the fonts installed; the font
files are not part of this repository.

## Applying the identity

- **README header**: `.github/assets/banner-{light,dark}.svg`, copies of
  `svg/lockup/lockup-horizontal-*`.
- **GitHub social preview**: upload `png/social/social-preview-dark.png`
  under Settings, General, Social preview; GitHub does not read it from the
  repository.
- **Avatar**: `png/icon/app-icon-dark-512.png`.
- **Web**: `svg/icon/favicon.svg` and `png/icon/favicon.ico`
  (`sizes="32x32"`).

## License

[TODO: terms for using the marks, if they differ from the repository's MIT license]
