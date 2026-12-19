# Art direction

## The generic-look test
Redesign if you see any of these:

- purple or blue gradients, glowing blobs, or glass cards used as the main idea
- a centred headline, one grey sentence, two buttons, then three equal cards
- every section with the same width, spacing and small label above the heading
- cards with icon, title and two lines, repeated down the page
- everything rounded, with the same soft shadow
- cream background, thin serif headline and one orange accent, used without a reason
- dark page with neon edges and a faint grid, used without a reason
- a floating 3D object that has nothing to do with the product
- headlines such as "Unlock your potential" or "Build smarter, faster"
- fake dashboards, fake reviews or invented numbers
- every item fading up on scroll

## Start from the subject
Take shapes, materials and movement from the client's own world. A coffee roaster has sacks, steam, burn marks and bean shapes. A bank app has receipts, ledgers, coins and stamps. Write down ten physical things from the subject, then choose one as the base of the visual language.

## Big layout moves
Choose one for the first screen, and others for later sections:

| Move | What it is |
|---|---|
| **Oversized word** | A headline running edge to edge, partly hidden by a 3D object or photo |
| **Cropped giant** | One object so large it leaves the screen on two sides |
| **Broken grid** | A strong grid that one element clearly ignores |
| **Layers** | Type behind and in front of the same object |
| **Tiny and huge** | Very small text beside a very large image, with lots of space |
| **Object tour** | One 3D object stays while the story changes around it on scroll |
| **Editorial spread** | Uneven columns, captions and images like a magazine |
| **Full-width index** | A list of large rows that reveal images on hover |
| **Scattered table** | Real objects placed freely, with clear order and spacing |

Bold does not mean busy. Each screen has **one** loud thing, and everything else supports it.

## Type
- Choose a display typeface with character that fits the subject, plus one quiet text face.
- Large contrast: the main headline is at least 5 times the body size on desktop.
- Set tight line spacing on big headings, and check every line break by eye.
- Load real fonts and check their licence. Body text is 16 px or larger.

## Colour
- One dominant colour covering a large area is stronger than five small accents.
- Take the palette from the subject, a photo or a material.
- Check contrast: 4.5:1 for body text and 3:1 for large text.

## 3D and floating elements
- 3D shows the product or the main idea. Give it real materials, soft shadows and one light direction.
- Float with depth: near objects are larger and move more, far ones are smaller and move less. Use 3 to 7 objects, with a few in front of the text edge.
- Motion is slow and small at rest, and answers the pointer or scroll with a soft delay.
- Keep objects away from headings, buttons and forms.
- Start with ThreeUI if connected, then Three.js, or a pre-rendered image or video when live 3D adds nothing.
- Limit the pixel ratio to 2, compress models, pause when off screen, and show a good still image on weak devices.

## Motion
- One signature moment per page, two on a long page. Small feedback everywhere else.
- Entrances 0.4–0.8 s, feedback 0.1–0.25 s. Ease out, without bouncing everything.
- Vary it: wipe, scale, rotate, mask, morph or move along a path.
- Scroll movement follows the story. Never trap or slow the user's scrolling.
- Animate transform and opacity where possible.
- With reduced motion on, remove travel and parallax and keep the content visible.

## Boldness levels
- **Striking:** clean structure, oversized type, one real 3D or photo moment.
- **Bold:** broken grid, layers, floating objects, one scroll scene. The default.
- **Wild:** the page behaves like an experience. Navigation and text stay easy to use.

Forms, checkout, dashboards and settings stay calm and familiar at every level.
