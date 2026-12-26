In [AR Glasses MicroLED Display (1)](./ar_microled_1_full_color_routes.html), we saw why conventional "grow a blanket wafer, then plasma-etch pixels" breaks down at the 2–4 µm scale required by AR glasses: **sidewall damage (侧壁缺陷)** scales up 10× as pixels shrink, and a uniform epiwafer can only emit a single color anyway.

Enter **Selective Area Epitaxy (SAE / 选区外延)** — a bottom-up crystal growth strategy that flips the manufacturing flow on its head. Instead of sculpting pixels out of a solid slab, you coat a GaN template with an inert dielectric mask (such as SiO₂ or SiNₓ), etch open microscopic windows where you want pixels to live, and send the wafer into the epitaxy reactor.

Because precursor atoms cannot stably nucleate on the dielectric mask, they either desorb or diffuse across the mask surface until they drop into an exposed GaN window. Crystals grow *only* where the mask is open, bounded by **natural, low-defect crystallographic facets** rather than plasma-scarred sidewalls.

That solves sidewall damage. Now comes the million-dollar question: **how do you get red, green, and blue light out of the same wafer?**

---

## The Indium Lever — and Two Ways to Grow RGB

In the InGaN material system, color is fundamentally a story about **Indium composition (铟含量)**. All else being equal, incorporating more Indium atoms into the InGaN quantum well narrows the semiconductor bandgap, reducing the photon energy released during electron-hole recombination. Push Indium higher, and emission shifts continuously from **Blue → Green → Red**.

Knowing this, there are two ways to use Selective Area Epitaxy to place RGB pixels side by side:

### 1. Multi-Step Selective Area Growth (分次选区生长 — Samsung Patent)

The most intuitive approach, illustrated in Samsung patent filings, is sequential:

1. Open only the **blue** subpixel windows → grow blue LEDs → seal them under a protective dielectric cap.
2. Open the **green** subpixel windows → grow green LEDs → cap them.
3. Open the **red** subpixel windows → grow red LEDs.

The advantage is clean process decoupling: each color gets its own optimized temperature and precursor ratio. The downside is harsh in manufacturing: three rounds of lithography, masking, etching, and regrowth, *plus* a nasty **thermal budget problem** — the LEDs grown first have to survive the intense high-temperature annealing of every subsequent growth cycle.

### 2. Single-Run Facet Pinch-Off (一次外延 — Raxium Patent WO 2021163231 A1)

This is where crystal physics turns into genuine engineering art. **Raxium** (later acquired by Google) patented a method (`WO 2021163231 A1`) that grows red, green, and blue LEDs in **one continuous epitaxy run** simply by varying the width of adjacent mask windows: **narrow, medium, and wide**.

Here is why it works: GaN crystals grow anisotropically — under tailored MOCVD conditions, the flat top **c-plane** grows much faster than the slanted, semipolar sidewalls. As a crystal rises out of a mask window, its inclined sidewalls gradually encroach inward, shrinking the flat top plateau until the crystal pinches off into a sharp **hexagonal pyramid apex** — at which point vertical top growth effectively halts.

Crucially, **a narrower window pinches off sooner than a wider window**:

1. **Stage 1 (Blue)**: Growth begins with low-In conditions across all three windows. All three crystals still have flat top surfaces, so all three grow a **blue** quantum well. Shortly afterward, the *narrow* window pinches off into a sharp tip and stops growing active layers.
2. **Stage 2 (Green)**: The reactor shifts to higher-In conditions for **green**. Only the *medium* and *wide* windows still have open flat tops, so green grows on them. Then the *medium* window pinches off.
3. **Stage 3 (Red)**: Finally, the reactor shifts to high-In conditions for **red**. Only the *wide* window still has a flat top left — so it receives the red active layer.

Two immediate engineering objections pop up — and Raxium's patent addresses both:

- *"Wait — doesn't the wide red pyramid still have buried blue and green quantum wells inside it? Won't all three colors light up at once?"*
  No, because **carrier-blocking barrier layers (势垒层)** are inserted between the color stages. Under forward bias, injected carriers are confined to the uppermost active region and prevented from recombining in the buried lower wells. Left emits blue, middle emits green, right emits red.
- *"Wait — the three pyramids have completely different heights! How do you bond them to a flat CMOS backplane?"*
  Figure 6 of the patent proposes **recessed starting trenches of staggered depths (不同起点，顶面齐平)**: the tallest red pyramid starts growing from the deepest trench, the green from a medium trench, and the blue from the shallowest — so when growth completes, all three emitters finish **coplanar at the top**.

---

## The Diameter-Color Paradox: Why "Smaller = Blue" Is a Myth

At this point, it is very tempting to walk away with a neat mental rule: *"Small hole = blue, big hole = red."*

**Don't.** In nanowire / nanocolumn selective area epitaxy, the exact *opposite* relationship can happen — and understanding why reveals how delicate nanoscale epitaxy really is.

Compare two landmark academic results:

- **Sophia University (上智大学, Prof. Katsumi Kishino 岸野团队, 2015)**: Using mask hole diameters from 90 nm to 210 nm at a 300 nm pitch (under 10 mA electroluminescence), **wider columns redshifted**. At the quantum well level, column diameters of **119 nm → 465 nm (blue)**, **145 nm → 489 nm (cyan)**, **188 nm → 510 nm (green)**, and **231 nm → 570 nm (yellow)**. Even keeping hole size fixed and nudging the center-to-center pitch from 300 nm to 350 nm shifted the emission wavelength!
- **McGill University, McMaster University & Samsung (2016)** — followed by **McGill, University of Michigan & NS Nanotech (2020)**: Using photoluminescence and later full monolithic RGB nanowire arrays, they observed the **complete opposite trend — thinner nanowires redshifted, thicker nanowires blueshifted!** In the 2020 demonstration, a single growth produced **~220 nm → Red**, **~420 nm → Green**, and **~630 nm → Blue**.

How can two top research groups get diametrically opposite diameter-to-color curves?

The culprit is **adatom sidewall diffusion (铟原子的侧壁迁移)** competing with vapor-phase supply and shadowing:

- Indium atoms don't only land directly on the top of a nanowire; many land on the vertical sidewalls and migrate upward to the top growth front.
- Under certain growth regimes (such as MBE), a **thinner nanowire** has a higher sidewall-collection-to-top-area ratio, funneling a higher concentration of Indium per unit top area — driving the bandgap down toward **red**.
- Under other regimes (such as MOCVD or different beam shadowing / pitch geometries), local precursor depletion, strain relaxation, or facet formation dominates — flipping the trend so **wider columns** incorporate more Indium.

The real lesson is humbling: **mask aperture geometry alone never determines color.** Emission wavelength is the coupled outcome of reactor physics (MOCVD vs. MBE), temperature, V/III flux ratio, array pitch, surface diffusion lengths, and which crystallographic facet (polar c-plane vs. semipolar inclined facet) actually hosts the quantum well.

---

## Pushing Red EQE and Monolithic Driver Integration (2024–2026)

Making blue and green via SAE is already tricky; making **efficient InGaN red** is the hardest boss fight in the entire field (高铟含量的氮化铟镓极难长好，效率低且光谱宽). Recent academic work from 2024 to 2026 shows how researchers are attacking both red efficiency and system integration:

- **Sophia University (2024)**: Demonstrated monolithic RGB nanocolumn arrays inside **5 × 5 µm² pixels** — though red remained notably dimmer with a broader emission spectrum (FWHM). Crucially, the team also demonstrated a **2.2 µm diameter InGaN red LED** grown on **semipolar inclined facets (斜面量子阱)**, reaching an **External Quantum Efficiency (EQE) of 2.1%** — roughly 21 photons escaping for every 1,000 injected electrons. Still modest compared to commercial blue LEDs, but a meaningful milestone for ultra-small monolithic InGaN red.
- **Jeonbuk National University et al. (韩国全北大学等, 2026)**: Further tuned nanorod morphology to sculpt inclined semipolar facets, modulating Indium uptake and wavelength directly through crystal shape control.
- **Shandong University (山东大学, Prof. Chao Liu 刘超团队)**: Tackled the *other* half of a display — driving electronics. On a **4-inch GaN transistor epiwafer**, they monolithically integrated a complete **2T1C pixel circuit** (switching transistor + driving transistor + storage capacitor) together with a Micro-LED on the exact same GaN material platform, verifying monochrome switching and dimming without heterogeneous flip-chip bonding.

Physics-wise, monolithic RGB on a single wafer is no longer science fiction — it works in labs across Japan, North America, Korea, Europe, and China. The harder question is: **who is actually turning this into wafers you can ship inside consumer AR glasses, and what stands between a lab demo and mass production?** That is what we will unpack in Part 3.

---

*Next up in this series:* **[AR Glasses MicroLED Display (3) — From Lab Wafer to Mass-Market AR Glasses](./ar_microled_3_industry_and_yield.html)**
