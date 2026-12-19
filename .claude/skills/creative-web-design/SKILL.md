---
name: creative-web-design
description: Design and build bold websites and UI with 3D, motion and unusual layouts. Sets up Figma, taste skill and ThreeUI, and researches Mobbin, Behance and Dribbble. Avoids generic AI looks.
---

# Creative Web Design

Designs and builds websites that look like a strong creative studio made them: big layouts, real typography, 3D objects, and motion with a purpose. It studies real references first and checks its own work in a browser.

## First run: setup

Do this once per computer, before the first design.

1. Check what is there:
   ```bash
   bash <skill>/scripts/setup.sh --check
   ```
   `<skill>` is this folder.
2. Tell the user in two or three lines what will be installed, and get one yes. Mention that skills run with the agent's permissions, and that the taste skill adds an automatic check at the end of design work. Then run:
   ```bash
   bash <skill>/scripts/setup.sh --install
   ```
   It installs the **taste skill** (`design-taste-frontend`), four motion and interface skills by Emil Kowalski, and the **Figma** plugin.
3. **Connect Figma.** Ask: "Shall we connect Figma now? It takes about a minute." If yes, have them type `/mcp`, choose **figma**, then **Authenticate** and **Allow access** in the browser. This is the direct connection, so no desktop bridge is needed. If `/mcp` is not available, they can connect Figma from the app's connector settings. The user signs in themselves.
4. **Offer the paid extras** only if the user has them or wants them:
   ```bash
   bash <skill>/scripts/setup.sh --add-threeui   # ready-made 3D sections, needs ThreeUI Pro
   bash <skill>/scripts/setup.sh --add-mobbin    # search real app and web screens, needs a paid Mobbin plan
   ```
   Both need a sign-in through `/mcp`. Without them, build 3D with Three.js and look at references in the browser.
5. Restart Claude Code so new skills and tools load.

Setup must never block the work. If something fails or is declined, say what is missing and continue. On Windows, use WSL.

## Step 1: Short brief

Ask only what is missing, in one message:

1. What is it for, and what should visitors do?
2. New design, a redesign, or an existing Figma file?
3. Any sites they love or hate?
4. Logo, colours, fonts, real photos or product images?
5. How bold: **striking**, **bold** or **wild**? Default is bold.
6. Where should it end up: Figma, code, or both?

Use real copy and images. Mark gaps clearly, and never invent reviews, customer logos, numbers or awards.

## Step 2: Research references

Do this before designing. Follow `references/research.md`. Look at 6 to 10 real pieces across:

- **Mobbin:** how real products solve a screen or flow
- **Behance:** full case studies and art direction
- **Dribbble:** visual details and unusual compositions
- **Awwwards or Godly:** live sites with motion and 3D

Open and look at the images, not only the titles. Save links and one lesson from each in `design/references.md`. Combine lessons from at least three, and never copy one design, its artwork or its text.

## Step 3: Three directions

Give three directions that differ in layout, type and main visual, not only in colour. For each:

- **Idea:** one sentence about the world of this page
- **First screen:** what is big, what is small, what moves
- **Signature moment:** the one thing people will remember
- **Type, colour and material**
- **From references:** which lesson it uses

Draw a quick wireframe of each first screen, in Figma if connected or in HTML. Recommend one and wait for the choice. If the user said to go ahead, choose the best one and say why.

## Step 4: Design and build

1. Read `references/art-direction.md` fully.
2. Load the `design-taste-frontend` skill for copy, spacing, real images and final checks. **Tell it that the brief asks for 3D and expressive motion.** If it disagrees with this skill about layout scale, 3D or motion, follow this skill. Its rules for readable copy, accessibility and honest content still apply.
3. Load `animate` for single movements and `choreograph` when several things move together.
4. **First screen first.** Build it for desktop and phone, look at it, and get a reaction before building the rest.
5. Build the other sections. Each needs its own layout, with one shared system of type, colour and spacing.

**Figma:** when connected, follow Figma's own skills. Use real auto layout, components, variables and named layers. For Figma to code, read the actual frame first and match it. For 3D or motion, put a still in Figma and build the movement in code.

**Code:** keep the project's existing framework. For a new site use HTML with Vite, or React if the user needs an app. Use GSAP for scroll stories and Three.js for real 3D:

```bash
npm install gsap three
```

## Step 5: Look, then fix

Open the page in a real browser at 1440, 768 and 390 px wide. Take screenshots from top to bottom, watch the motion, and compare with the chosen direction.

- [ ] With the logo covered, it could not belong to any random company
- [ ] The first screen has one clear focal point and one memorable move
- [ ] No two neighbouring sections share the same layout
- [ ] It passes every line of the generic-look test in `references/art-direction.md`
- [ ] Text is readable over every image and 3D scene, and nothing overlaps by accident
- [ ] Phone layout is designed, not only stacked
- [ ] Works with a keyboard and with reduced motion turned on
- [ ] Scrolling stays smooth, and the page is useful before 3D loads
- [ ] No console errors, dead links or missing images

Fix what fails before showing it. Then share the result, the main choices and anything still missing.
