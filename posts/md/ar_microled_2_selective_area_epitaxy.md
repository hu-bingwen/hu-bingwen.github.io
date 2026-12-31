**Selective Area Growth (SAG / 选区外延)** — a bottom-up crystal growth strategy that flips the manufacturing flow on its head. Instead of sculpting pixels out of a solid wafer, you coat a GaN template with a mask (such as SiO₂ or Si₃N₄), etch open windows where you want pixels to live, and send the wafer into the epitaxy reactor.

There are 2 ways of Monolithic RGB SAG:

Multi-Step and Single step.

---



## Growing Monolithic RGB: Multi-Step 

In the InGaN material system, incorporating more Indium shifts emission continuously from **Blue → Green → Red**. The most direct way to put all three colors on one wafer is **Multi-Step Selective Area Growth (分次选区生长)** — for instance, Samsung Electronics' approach ([US 2026/0150460 A1](https://patents.google.com/patent/US20260150460A1/en)), which opens blue windows, grows and caps blue, then repeats separate lithography and regrowth cycles for green and red. While each color gets its own process window, three sequential regrowth cycles multiply cost and expose earlier-grown LEDs to harsh high-temperature thermal budgets.

![3D cutaway illustration of Samsung Multi-Step Selective Area Growth (US 2026/0150460 A1)](../images/samsung_multistep_sag_3d.jpg)
*3D schematic adapted from Samsung Electronics' multi-step SAG patent ([US 2026/0150460 A1](https://patents.google.com/patent/US20260150460A1/en)): three sequential mask-open, cap, and regrowth cycles allow independent color optimization at the cost of extra lithography steps and repeated thermal stress.*

---



## Growing Monolithic RGB: Single-Step

In **May 2022**, Google acquired **Raxium**, a startup dedicated to ultra-dense monolithic Micro-LEDs. Their core breakthrough is published in patent **[WO 2021/163231 A1](https://patents.google.com/patent/WO2021163231A1/en)** (*"Display Device and Associated Method"*; U.S. counterpart **[US 2022/0352253 A1](https://patents.google.com/patent/US20220352253A1/en)**).

Instead of running the epitaxy reactor three separate times, Raxium found a way to grow red, green, and blue LEDs side by side in **one single growth run (一次外延)**. The trick is surprisingly intuitive once you see the geometry.

### 1. Controlling Color with Window Size (FIG. 4)

Under the right growth conditions, GaN crystals naturally grow upward like **pyramids**: the flat top grows fast, while the slanted sides barely grow at all. As a crystal rises out of an opening in the mask, its angled sidewalls gradually close inward, shrinking the flat top until it **pinches off into a sharp point**. Once it becomes a point, it stops growing new light-emitting layers.

Thus, a narrow window pinches off quickly, a medium window takes longer, and a wide window stays flat the longest.

![3D cutaway render of Raxium WO 2021/163231 A1 FIG. 4 — LED color selection by selective area growth opening width](../images/raxium_fig4_aperture_3d.jpg)
*3D cutaway based on FIG. 4 of Raxium's [WO 2021/163231 A1](https://patents.google.com/patent/WO2021163231A1/en) / [US 2022/0352253 A1](https://patents.google.com/patent/US20220352253A1/en): narrow, medium, and wide mask openings pinch off at different stages of one continuous growth run to form Blue, Green, and Red LEDs.*

So in a single uninterrupted run, engineers simply ramp up the Indium concentration step by step:

1. **Grow Blue first**: At the start, all three windows still have flat tops, so all three grow a **Blue** emitting layer. Right afterward, the **narrowest window** pinches off into a sharp tip and stops growing — locking it in as a **Blue LED**.
2. **Grow Green second**: Next, the reactor increases Indium for **Green**. Because the narrow pyramid has already pinched off, the green layer only forms on the **medium and wide** windows. Soon after, the **medium window** pinches off — locking it in as a **Green LED**.
3. **Grow Red last**: Finally, the reactor pushes Indium even higher for **Red**. Only the **widest window** still has a flat top left — turning it into a **Red LED**.

### 2. Why Don't the Lower Layers Light Up Too?

Looking at **FIG. 4**, an obvious question pops up: the Red pyramid still has Blue and Green layers buried underneath it. When you turn on the power, why don't all three colors light up at once?

Between each color stage, Raxium inserts thin **carrier-blocking barrier layers (势垒层)** that act like electrical walls. When current flows down from the top metal electrode, charges get trapped inside the **very top light-emitting layer** and cannot reach the buried layers below. As a result, the left pixel only emits blue, the middle only emits green, and the right only emits red.

### 3. Making All Three the Same Height with "Head-Start Trenches" (FIG. 6 & FIG. 11)

**FIG. 4** solves single-run color growth, but leaves a practical packaging headache: Blue is short, Green is medium, and Red is tall. Pressing uneven pyramids onto a flat CMOS driver chip is nearly impossible.

Raxium's fix in **FIG. 6** , the **pre-etching starting trenches of different depths into the substrate before growth begins (不同起点，顶面齐平)**:

![3D cutaway render of Raxium WO 2021/163231 A1 FIG. 6 — LED color selection by recessed SAG opening depth for coplanar top height](../images/raxium_fig6_trenches_3d.jpg)
*3D cutaway based on FIG. 6 of Raxium's [WO 2021/163231 A1](https://patents.google.com/patent/WO2021163231A1/en): starting Red in the deepest trench, Green in a medium trench, and Blue in the shallowest trench brings all three tops to the same flat height while hiding inactive lower layers below the mask.*

This single geometric tweak delivers two big wins at once:

1. **Flat, Equal Top Heights**: The tallest Red LED starts at the bottom of the deepest trench, Green starts in a medium trench, and Blue starts in the shallowest. By the end of the run, all three pop out above the mask at **virtually the same height (within ~5%)**, ready to bond directly onto a flat CMOS backplane.
2. **Extra Protection Against Color Crosstalk (双保险防串光)**: All the inactive buried Blue and Green layers stay safely tucked **below the mask inside the trenches**, so the top metal electrodes never even physically touch them.

Finally, **FIG. 11** shows the straightforward finishing steps from growth to working pixels: grow the equal-height RGB emitters in one pass (`1100A`), coat their tops with individual metal contacts (`1100B`), and etch narrow trenches between them (`1100C`) so each subpixel can be switched on and off independently:

![3D cutaway render of Raxium WO 2021/163231 A1 FIG. 11 — Single continuous SAG with uniform height from growth to isolation](../images/raxium_fig11_process_3d.jpg)
*3D process flow based on FIG. 11 of Raxium's [WO 2021/163231 A1](https://patents.google.com/patent/WO2021163231A1/en): (`1100A`) equal-height growth, (`1100B`) top metal contacts, and (`1100C`) trench isolation between RGB subpixels.*

### 4. After Growth: Flip-Chip Bonding, Substrate Removal & Where the Light Exits

Once the coplanar RGB array is grown and topped with opaque metal p-contacts, the entire wafer gets flipped upside down — and light exits through what used to be the bottom (substrate) side:

![3D cutaway illustration of flip-chip CMOS bonding, substrate removal, and upward light extraction through n-GaN](../images/raxium_flipchip_extraction_3d.jpg)
*Post-growth integration flow: (1) flip and hybrid-bond the coplanar RGB array onto a silicon CMOS driver backplane, (2) strip the growth substrate from the top, and (3) extract light upward through transparent ITO and microlenses.*

1. **Planarize & Flip-Chip Bond to CMOS (平坦化与倒装键合)**: The wafer is planarized with dielectric, exposing the flat metal contact pads, then flipped upside down and **hybrid-bonded** directly onto a silicon CMOS driver backplane so each RGB pixel connects to its own driving transistor. Because the metal p-contacts now sit *underneath* the emitters, they double as tiny **mirrors** that reflect light upward.
2. **Remove the Growth Substrate (剥离原始衬底)**: With the LEDs now anchored to the CMOS chip, the original growth substrate (now sitting on top!) is stripped away — via **Laser Lift-Off (LLO / 激光剥离)** for sapphire, or grinding and etching for silicon — and the exposed n-GaN buffer is thinned down to a clean, uniform surface.
3. **Top Emission, Common Cathode & Microlenses (出光、公共阴极与微透镜)**: Light now escapes cleanly out of this newly exposed n-GaN side. Notice one subtle beauty of growing **Blue first → Green second → Red last**: when flipped, Red light passes through the buried Green and Blue layers, and Green light passes through the buried Blue layer — because shorter-wavelength layers have a **wider bandgap**, they are naturally **transparent** to longer-wavelength light, avoiding self-absorption! Finally, a transparent common n-electrode (such as ITO / 透明公共阴极) and optional **microlenses (微透镜)** are added on top to steer the light straight into the AR glasses' waveguide.

---

## Others: The Diameter-Color Paradox: Why "Smaller = Blue" Is a Myth

After seeing Raxium's pyramids, it is tempting to memorize a simple rule: *"Small window = blue, big window = red."*

However, in nanoscale selective area growth (nanowires / nanocolumns), the exact *opposite* relationship can happen — depending entirely on growth physics:

- **Sophia University (上智大学, Prof. Katsumi Kishino 岸野团队, 2015)** — [*Electronics Letters* 51(11), 852–854 (DOI: 10.1049/el.2015.0770)](https://doi.org/10.1049/el.2015.0770): Using RF-MBE selective-area growth with mask holes from 90 nm to 210 nm at a 300 nm triangular pitch (10 mA electroluminescence), **wider nanocolumns redshifted**. At the MQW level, diameters of **119 nm → 465 nm (blue)**, **145 nm → 489 nm (sky-blue)**, **188 nm → 510 nm (green)**, and **231 nm → 570 nm (yellow)** — and expanding the pitch from 300 nm to 350 nm shifted emission all the way into red.
- **McGill University, McMaster University & Samsung (Yong-Ho Ra, Zetian Mi et al., 2016)** — [*Nano Letters* 16(7), 4608–4615 (DOI: 10.1021/acs.nanolett.6b01929)](https://doi.org/10.1021/acs.nanolett.6b01929): Measured photoluminescence on InGaN/GaN dot-in-nanowire pixels and saw the **complete opposite trend — thinner nanowires redshifted, while wider nanowires blueshifted!**
- **McGill, University of Michigan & NS Nanotech (Xianhe Liu, Zetian Mi et al., 2020)** — [*Journal of the Society for Information Display* 28(5), 410–417 (DOI: 10.1002/jsid.899)](https://doi.org/10.1002/jsid.899): Extended this inverse scaling to monolithic submicron RGB nanowire pixels grown in a single run: **~220 nm → Red**, **~420 nm → Green**, and **~630 nm → Blue**.

Why do two world-class groups get inverted diameter-color curves? The culprit is **Indium adatom sidewall diffusion (铟原子的侧壁迁移)** competing with beam shadowing and local precursor supply:

- Indium adatoms don't only land directly on the nanowire top; many strike the vertical sidewalls and diffuse upward to the top growth front.
- In diffusion-dominated MBE regimes, a **thinner nanowire** has a higher sidewall-collection-to-top-area ratio, funneling a higher concentration of Indium onto the smaller top cap → **redshift**.
- In shadowing- or strain-dominated regimes (or different pitch/reactor conditions), narrower apertures receive less Indium or different facet profiles → **wider columns redshift**.

The lesson is clear: **mask aperture geometry alone never dictates color.** Final wavelength is the coupled outcome of growth method (MOCVD vs. MBE), temperature, V/III flux ratio, array pitch, surface diffusion lengths, and crystal facet orientation.

---

## Other: Pushing Red EQE & Monolithic Driver Integration

Making blue and green via SAG is tough; making **efficient InGaN red** is the hardest boss fight in the field (高铟含量的 InGaN 极难长好，效率低且光谱宽). Recent academic milestones show steady progress on both red efficiency and system-level integration:

- **Sophia University — Monolithic RGBY Pixels & 2.1% EQE Red Nanocolumns (Kishino et al.)**: First demonstrated individually driven **5 × 5 µm²** monolithic RGBY nanocolumn pixel arrays ([*Applied Physics Express* 13, 014003 (2020), DOI: 10.7567/1882-0786/ab5ad3](https://doi.org/10.7567/1882-0786/ab5ad3)), though red remained dimmer with broader FWHM. In January 2024, the team achieved a breakthrough **ϕ2.2 µm red InGaN nanocolumn μ-LED** leveraging inclined semipolar facets (斜面量子阱) with an on-wafer **EQE of 2.1%** (~21 photons per 1,000 injected electrons) — [*Applied Physics Express* 17, 014004 (2024), DOI: 10.35848/1882-0786/ad10ec](https://doi.org/10.35848/1882-0786/ad10ec).
- **Jeonbuk National University (Min-Seok Lee, Yong-Ho Ra et al., 2026)** — [*Crystal Growth & Design* (2026), DOI: 10.1021/acs.cgd.5c01475](https://doi.org/10.1021/acs.cgd.5c01475): Engineered InGaN/GaN nanorod morphology via selective-area MOCVD to sculpt semipolar facets, directly tuning Indium incorporation and multicolor emission through crystal shape control.
- **Shandong University (Yipin Gao & Prof. Chao Liu 刘超团队, 2026)** — [*Optics Letters* 51(8), 2160–2163, DOI: 10.1364/OL.593095](https://doi.org/10.1364/OL.593095): Attacked the *driving* half of the display. Using a **4-inch GaN HEMT epiwafer**, they monolithically integrated a complete **2T1C pixel circuit** (switching transistor + driving transistor + storage capacitor) with a μ-LED on the exact same GaN platform, demonstrating monochrome switching and dimming without heterogeneous flip-chip bonding.

Physics-wise, monolithic RGB on a single wafer is no longer science fiction — it works in labs across Japan, North America, Korea, Europe, and China. The harder question is: **who is actually turning this into wafers you can ship inside consumer AR glasses, and what stands between a lab demo and mass production?** That is what we will unpack in Part III.

---

*Next up in this series: AR Glasses MicroLED Display III — From Lab Wafer to Mass-Market AR Glasses (Coming soon).*
