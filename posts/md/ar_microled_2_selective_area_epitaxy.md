Enter **Selective Area Epitaxy (SAE / 选区外延)** — a bottom-up crystal growth strategy that flips the manufacturing flow on its head. Instead of sculpting pixels out of a solid slab, you coat a GaN template with a dielectric mask (such as SiO₂ or Si₃N₄), etch open windows where you want pixels to live, and send the wafer into the epitaxy reactor.

Because precursor atoms cannot stably nucleate on the dielectric mask, they either desorb or diffuse across the mask surface until they drop into an exposed GaN window. Crystals grow *only* where the mask is open, bounded by **natural, low-defect crystallographic facets** rather than plasma-scarred sidewalls.

That solves sidewall damage. Now comes the million-dollar question: **how do you get red, green, and blue light out of the same wafer?**

---

## Growing Monolithic RGB: Multi-Step vs. Raxium's Single-Run Patent

In the InGaN material system, incorporating more Indium shifts emission continuously from **Blue → Green → Red**. The most direct way to put all three colors on one wafer is **Multi-Step Selective Area Growth (分次选区生长)** — for instance, Samsung Electronics' approach ([US 2026/0150460 A1](https://patents.google.com/patent/US20260150460A1/en)), which opens blue windows, grows and caps blue, then repeats separate lithography and regrowth cycles for green and red. While each color gets its own process window, three sequential regrowth cycles multiply cost and expose earlier-grown LEDs to harsh high-temperature thermal budgets.

![3D cutaway illustration of Samsung Multi-Step Selective Area Growth (US 2026/0150460 A1)](../images/samsung_multistep_sag_3d.jpg)
*3D schematic adapted from Samsung Electronics' multi-step SAG patent ([US 2026/0150460 A1](https://patents.google.com/patent/US20260150460A1/en)): three sequential mask-open, cap, and regrowth cycles allow independent color optimization at the cost of extra lithography steps and repeated thermal stress.*

The real breakthrough comes when you eliminate multi-pass regrowth altogether — which brings us to **Raxium**.

---

## Deep Dive: Raxium's Single-Pass Facet-Termination Patent

In **May 2022**, Google acquired **Raxium**, a Fremont-based startup dedicated to ultra-dense monolithic Micro-LEDs. The intellectual core behind their monolithic RGB strategy is laid out in PCT patent application **[WO 2021/163231 A1](https://patents.google.com/patent/WO2021163231A1/en)** (*"Display Device and Associated Method"*, invented by Raxium CTO Gang He; U.S. family publication **[US 2022/0352253 A1](https://patents.google.com/patent/US20220352253A1/en)**, priority Feb 10, 2020).

Rather than running three separate epitaxy passes, Raxium exploits **anisotropic crystal facet kinetics** to grow red, green, and blue LEDs side by side in **one continuous epitaxial pass (一次外延)**.

### 1. Color Selection by Aperture Width & Self-Terminating Facets (FIG. 4)

Under tailored MOCVD growth conditions, GaN grows rapidly on the flat top **c-facet**, while growth on the slanted **p-facets (inclined semipolar sidewalls)** is almost completely suppressed. As crystal material rises out of an opening in the SiO₂ / Si₃N₄ SAG mask (`430`), the slow-growing inclined facets encroach inward, narrowing the flat top plateau until the crystal **self-terminates into a sharp pyramid apex** — after which no further active layers can deposit on top of it.

Crucially, **narrower mask openings pinch off sooner than wider ones**:

![3D cutaway render of Raxium WO 2021/163231 A1 FIG. 4 — LED color selection by selective area growth opening width](../images/raxium_fig4_aperture_3d.jpg)
*3D cutaway based on FIG. 4 of Raxium's [WO 2021/163231 A1](https://patents.google.com/patent/WO2021163231A1/en) / [US 2022/0352253 A1](https://patents.google.com/patent/US20220352253A1/en): three apertures (`431`, `432`, `433`) of increasing width in SAG mask `430` self-terminate at different stages of a single epitaxial run to yield Blue (`401`), Green (`402`), and Red (`403`) emitters.*

Walk through the single-pass sequence shown in **FIG. 4** above:

1. **Stage 1 — Blue QW (`443`)**: Growth starts across all three openings (`431`, `432`, `433`) on substrate `405` (buffer `410` + AlGaInN hole-blocking layer `420`). All three crystals still have open c-plane plateaus, so all three deposit the **blue active QW region** (`443(1)–443(3)`) capped by n-type barrier `444`. Right after barrier `444(1)`, the **narrow aperture `431` pinches off into a sharp tip** — locking Emitter `401` in as a **Blue LED**.
2. **Stage 2 — Green QW (`452`)**: The reactor shifts conditions (higher Indium) to grow hole-blocking layer `451`, **green active QW `452`**, and n-type barrier `453`. Because Emitter `401` has already terminated, green layers only grow on apertures `432` and `433`. Right after `453(1)`, the **medium aperture `432` pinches off** — locking Emitter `402` in as a **Green LED**.
3. **Stage 3 — Red QW (`462`)**: Finally, the reactor shifts to high-Indium conditions for hole-blocking layer `461`, **red active QW `462`**, and n-type barrier `463`. Only the **wide aperture `433`** still has a flat top plateau left — making Emitter `403` a **Red LED**.
4. **Top p-Layers (`471–473`)**: The pass finishes with p-type electron-blocking layer (`471`), p-type contact layer (`472`), and ohmic metal (`473`).

### 2. Why Don't the Buried Blue and Green Wells Inside Red Light Up?

Look closely at Emitter `403` (Red) in **FIG. 4**: sitting underneath its red active region `462`, it still physically contains both the buried green QW `452(2)` and buried blue QW `443(3)`! Why doesn't forward bias make all three colors glow simultaneously?

Raxium solves this with **inter-stage n-type barrier layers (`444`, `453`) paired with AlGaInN hole-blocking layers (`442`, `451`, `461`)**:

- Under forward bias, injected holes from the top p-contact (`472`/`473`) are confined to the **uppermost active QW** (`462` in Red, `452(1)` in Green).
- The thick n-type barriers (`453(2)` and `444(3)`) suppress current flow and block holes from reaching the buried lower wells — keeping `443(3)` and `452(2)` electrically dark.
- Notice a subtle catch in **FIG. 4**, though: because `472(2)` drapes down the outer pyramid slope right past the edges of buried QW `443(2)`, the patent notes that lower flank portions of p-contact `472` must be partially removed/etched away to prevent accidental sidewall hole injection into buried wells.

### 3. The Masterstroke: Staggered Recessed Trenches (FIG. 6 & FIG. 11)

Even with buried wells suppressed, **FIG. 4** leaves an obvious packaging headache: **Blue (`401`), Green (`402`), and Red (`403`) end up at three wildly different heights!** Try flip-chip bonding uneven pyramids onto a flat silicon CMOS backplane and you get instant contact failures.

Raxium's **FIG. 6** solves *both* the height mismatch and the sidewall-crosstalk problem in a single geometric move — **etching recessed starting trenches of staggered depths (`611 < 612 < 613`) into substrate `605` before growth begins (不同起点，顶面齐平)**:

![3D cutaway render of Raxium WO 2021/163231 A1 FIG. 6 — LED color selection by recessed SAG opening depth for coplanar top height](../images/raxium_fig6_trenches_3d.jpg)
*3D cutaway based on FIG. 6 of Raxium's [WO 2021/163231 A1](https://patents.google.com/patent/WO2021163231A1/en): starting Red (`603`) in the deepest trench (`613`), Green (`602`) in a medium trench (`612`), and Blue (`601`) in the shallowest trench (`611`) brings all three emitters to uniform top height while burying inactive lower QWs safely beneath the SAG mask `630`.*

This recessed architecture delivers two huge engineering wins at once:

1. **Coplanar Top Surfaces (within ~5%)**: Because the tallest emitter (`603`, Red) climbs out of the deepest recess (`613`), by the end of the single MOCVD run all three emitters (`601`, `602`, `603`) protrude to substantially the same height above the mask — making planarization and CMOS wafer bonding practical.
2. **Physical Isolation of Buried QWs (双保险防串光)**: Look at where the buried blue QW `643(2)` (inside Green) and buried blue/green QWs `643(3)` & `652(2)` (inside Red) sit in **FIG. 6** — they are completely **tucked inside the recessed trenches below the dielectric SAG mask `630`**. The top p-contact (`672`) and ohmic metal (`673`) never even physically come near the buried lower quantum wells!

Finally, **FIG. 11** illustrates how this uniform-height growth (`1100A`) moves seamlessly into device fabrication: depositing individual p-type ohmic contacts `673(1)–(3)` (`1100B`), followed by mesa/trench isolation into substrate `1105` (`1100C`) to yield electrically independent, coplanar RGB subpixels ready for backplane integration:

![3D cutaway render of Raxium WO 2021/163231 A1 FIG. 11 — Single continuous SAG with uniform height from growth to isolation](../images/raxium_fig11_process_3d.jpg)
*3D process flow based on FIG. 11 of Raxium's [WO 2021/163231 A1](https://patents.google.com/patent/WO2021163231A1/en): (`1100A`) as-grown coplanar RGB emitters, (`1100B`) p-contact metallization, and (`1100C`) electrical isolation etching.*

---

## The Diameter-Color Paradox: Why "Smaller = Blue" Is a Myth

After seeing Raxium's pyramids, it is tempting to memorize a simple rule: *"Small window = blue, big window = red."*

**Don't.** In nanoscale selective area epitaxy (nanowires / nanocolumns), the exact *opposite* relationship can happen — depending entirely on growth physics:

- **Sophia University (上智大学, Prof. Katsumi Kishino 岸野团队, 2015)** — [*Electronics Letters* 51(11), 852–854 (DOI: 10.1049/el.2015.0770)](https://doi.org/10.1049/el.2015.0770): Using RF-MBE selective-area growth with mask holes from 90 nm to 210 nm at a 300 nm triangular pitch (10 mA electroluminescence), **wider nanocolumns redshifted**. At the MQW level, diameters of **119 nm → 465 nm (blue)**, **145 nm → 489 nm (sky-blue)**, **188 nm → 510 nm (green)**, and **231 nm → 570 nm (yellow)** — and expanding the pitch from 300 nm to 350 nm shifted emission all the way into red.
- **McGill University, McMaster University & Samsung (Yong-Ho Ra, Zetian Mi et al., 2016)** — [*Nano Letters* 16(7), 4608–4615 (DOI: 10.1021/acs.nanolett.6b01929)](https://doi.org/10.1021/acs.nanolett.6b01929): Measured photoluminescence on InGaN/GaN dot-in-nanowire pixels and saw the **complete opposite trend — thinner nanowires redshifted, while wider nanowires blueshifted!**
- **McGill, University of Michigan & NS Nanotech (Xianhe Liu, Zetian Mi et al., 2020)** — [*Journal of the Society for Information Display* 28(5), 410–417 (DOI: 10.1002/jsid.899)](https://doi.org/10.1002/jsid.899): Extended this inverse scaling to monolithic submicron RGB nanowire pixels grown in a single run: **~220 nm → Red**, **~420 nm → Green**, and **~630 nm → Blue**.

Why do two world-class groups get inverted diameter-color curves? The culprit is **Indium adatom sidewall diffusion (铟原子的侧壁迁移)** competing with beam shadowing and local precursor supply:

- Indium adatoms don't only land directly on the nanowire top; many strike the vertical sidewalls and diffuse upward to the top growth front.
- In diffusion-dominated MBE regimes, a **thinner nanowire** has a higher sidewall-collection-to-top-area ratio, funneling a higher concentration of Indium onto the smaller top cap → **redshift**.
- In shadowing- or strain-dominated regimes (or different pitch/reactor conditions), narrower apertures receive less Indium or different facet profiles → **wider columns redshift**.

The lesson is clear: **mask aperture geometry alone never dictates color.** Final wavelength is the coupled outcome of growth method (MOCVD vs. MBE), temperature, V/III flux ratio, array pitch, surface diffusion lengths, and crystal facet orientation.

---

## Pushing Red EQE & Monolithic Driver Integration (2020–2026)

Making blue and green via SAE is tough; making **efficient InGaN red** is the hardest boss fight in the field (高铟含量的 InGaN 极难长好，效率低且光谱宽). Recent academic milestones show steady progress on both red efficiency and system-level integration:

- **Sophia University — Monolithic RGBY Pixels & 2.1% EQE Red Nanocolumns (Kishino et al.)**: First demonstrated individually driven **5 × 5 µm²** monolithic RGBY nanocolumn pixel arrays ([*Applied Physics Express* 13, 014003 (2020), DOI: 10.7567/1882-0786/ab5ad3](https://doi.org/10.7567/1882-0786/ab5ad3)), though red remained dimmer with broader FWHM. In January 2024, the team achieved a breakthrough **ϕ2.2 µm red InGaN nanocolumn μ-LED** leveraging inclined semipolar facets (斜面量子阱) with an on-wafer **EQE of 2.1%** (~21 photons per 1,000 injected electrons) — [*Applied Physics Express* 17, 014004 (2024), DOI: 10.35848/1882-0786/ad10ec](https://doi.org/10.35848/1882-0786/ad10ec).
- **Jeonbuk National University (Min-Seok Lee, Yong-Ho Ra et al., 2026)** — [*Crystal Growth & Design* (2026), DOI: 10.1021/acs.cgd.5c01475](https://doi.org/10.1021/acs.cgd.5c01475): Engineered InGaN/GaN nanorod morphology via selective-area MOCVD to sculpt semipolar facets, directly tuning Indium incorporation and multicolor emission through crystal shape control.
- **Shandong University (Yipin Gao & Prof. Chao Liu 刘超团队, 2026)** — [*Optics Letters* 51(8), 2160–2163, DOI: 10.1364/OL.593095](https://doi.org/10.1364/OL.593095): Attacked the *driving* half of the display. Using a **4-inch GaN HEMT epiwafer**, they monolithically integrated a complete **2T1C pixel circuit** (switching transistor + driving transistor + storage capacitor) with a μ-LED on the exact same GaN platform, demonstrating monochrome switching and dimming without heterogeneous flip-chip bonding.

Physics-wise, monolithic RGB on a single wafer is no longer science fiction — it works in labs across Japan, North America, Korea, Europe, and China. The harder question is: **who is actually turning this into wafers you can ship inside consumer AR glasses, and what stands between a lab demo and mass production?** That is what we will unpack in Part III.

---

*Next up in this series: AR Glasses MicroLED Display III — From Lab Wafer to Mass-Market AR Glasses (Coming soon).*
