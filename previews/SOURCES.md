# Starter design previews

The existing Unsplash images in `assets/img/` are temporary, including those in the review gallery’s screenshots. They are used under the [Unsplash License](https://unsplash.com/license). No photograph represents the actual instructor or a confirmed teaching location.

| File | Preview | Source |
| --- | --- | --- |
| about-warrior.webp | 1, 3, 5 | [Unsplash](https://images.unsplash.com/photo-1713201679128-38da5657f611) |
| candle-blocks.webp | 5 | [Unsplash](https://images.unsplash.com/photo-1579016749257-3f5205b5e5ae) |
| class-group.webp | 3 | [Unsplash](https://images.unsplash.com/photo-1787647089633-37e49ee2e054) |
| class-online.webp | 2 | [Unsplash](https://images.unsplash.com/photo-1758599879133-e1f34aeccf63) |
| class-private.webp | 1, 2, 3, 4 | [Unsplash](https://images.unsplash.com/photo-1567281105113-a9b2effdc9a8) |
| cork-blocks.webp | 1, 3 | [Unsplash](https://images.unsplash.com/photo-1646239646963-b0b9be56d6b5) |
| dancer.webp | 3 | [Unsplash](https://images.unsplash.com/photo-1554245064-3ab88761ac5d) |
| forest-tree-pose.webp | 2 | [Unsplash](https://images.unsplash.com/photo-1534096210335-a3b961613bb5) |
| forward-fold.webp | 4 | [Unsplash](https://images.unsplash.com/photo-1767611104887-2db75e031490) |
| hero-window.webp | 3 | [Unsplash](https://images.unsplash.com/photo-1697060598741-7ca9b696febb) |
| mats-light.webp | 4, 5 | [Unsplash](https://images.unsplash.com/photo-1763004871583-4183d64096b1) |
| park-sunset.webp | 2 | [Unsplash](https://images.unsplash.com/photo-1758274535230-3641d0632878) |
| portrait.webp | 3 | [Unsplash](https://images.unsplash.com/photo-1667890785988-8da12fd0989b) |
| seated.webp | 2, 3, 5 | [Unsplash](https://images.unsplash.com/photo-1552196563-55cd4e45efb3) |
| sunset-silhouette.webp | 2 | [Unsplash](https://images.unsplash.com/photo-1544367567-0f2fcb009e0b) |

## Fonts and artwork

DM Sans, Cormorant Garamond, Italiana, Fraunces, Manrope and Bodoni Moda are self-hosted Latin subsets from Fontsource. The SIL Open Font Licenses are included in `fonts/`. The line drawings and temporary brand treatments are original to these concepts.

## Design notes

The main action is a booking inquiry. Each page has five navigation links after the opening section. These concepts use Kingmaker’s Earthy Minimal roles with cream, warm brown and blush derived from the client brief and Quad 059. They retain the intended palette with either OS appearance.

- Morning Light pairs an arched photograph and botanical line work with an ivory background.
- Open Air uses full-width photography, manual slide controls and expandable class descriptions.
- Soft Bloom centers the headline between portraits and illustrates each class.
- Studio Rhythm uses a desktop side menu and a modular sans-serif layout.
- Afterglow pairs a dark masthead with a photographic diptych and a class directory.

[Archetype Yoga](https://archetype.yoga/private-sessions) informed the contact-first path. [Pilates with Paige](https://www.pilateswithpaige.com/work-with-me) informed the emphasis on format, duration and location. The instructor’s own answers supply the class information.

Edit the shared public copy and markup in `tools/build-previews.py` and run it with Python 3.9 or later. The static previews need no runtime dependency. After a visual change, refresh the corresponding 800 × 500 WebP in `previews/covers/` from a 1440 × 900 opening screenshot. Preview forms display entered text only on the page. They have no delivery service.
