In an earlier note on [Color Science and MicroLED](./1_color_science_and_microled.html), I mentioned that Micro-LED is recognized as an endgame display technology for AR glasses. It has high brightness, ultra-high contrast, long lifetime, and suitable for miniature devices. Yet if you look closely at the full-color Micro-LED AR glasses actually shipping today, almost none of them use a single full-color Micro-LED panel.

Instead, they rely on the X-cube solution — one red, one green, one blue — combined through an X-cube dichroic prism (三片合光).



---



## The nightmare of X-cube (三片合光)

In an X-cube light engine, the red, green, and blue panels each project their own channel of an image. The X-cube prism overlays all three optical paths onto the same focal plane so your eye will see pure white.

The Key challenges are: **Alignment** and **Form Factor**

![JBD Hummingbird X-Cube Optical Engine and 4 µm Misalignment Color Fringing](../images/jbd_hummingbird_xcube.jpg)

**JBD's Hummingbird** monochrome Micro-LED platform: a 640 × 480 resolution display with a **4 µm pixel pitch**. At that scale, mechanical assembly tolerances is a big one:

- If the red panel shifts by just **4 µm** horizontally relative to green and blue, the entire red channel slips over by **one full pixel column**. Instantly, your image develops a **red fringe on one edge and a cyan fringe on the opposite edge (彩边)**.
- Worse still, three panels + an X-cube prism + alignment brackets eat up precious **volume, weight, and cost** for the AR glasses (super sensitive to these metrics).

Even if you manage to align all three panels with sub-micron precision at the factory, thermal expansion, glue curing shrinkage, and mechanical drops can undo everything. This is why everyone in AR wants **monolithic single RGB panel (单片全彩)**

---



As we know the monolithic single RGB panel can address all of these problems, what hampers industry to develop?



---

## Four Routes to Single-Panel Full Color

Before jumping to epitaxy discussion, researchers and startups have explored four major ways to put RGB onto a single front-plane. Each solves one headache while introducing a brand-new one, no free-lunch.

| Technical Route | Core Mechanism | Notable Demo / Product | Key Bottleneck |
| :--- | :--- | :--- | :--- |
| **Mass Transfer (巨量转移)** | Pick-and-place discrete R, G, B micro emitters onto one plane | ETRI et al. (2026): 32 × 32 full-color array on glass | Scaling to 640 × 480 × 3 = **921,600 dies** at micron scale destroys yield & throughput |
| **Vertical Stacking (垂直堆叠)** | Transfer & bond R, G, B epi-layers vertically on top of each other | MIT (2023); JBD "Phoenix" (凤凰, 2023) | Complex multi-wafer bonding, optical loss through upper layers, 3-level electrode routing |
| **QD Color Conversion (量子点色转换)** | Uniform blue LED array + red/green quantum dot color converters | **Saphlux (赛富乐斯) T3**: 0.13", 320 × 240, NPQD (4 µm *subpixel* pitch) | Blue leakage, QD reliability under high flux, lower effective full-color pixel density |
| **Current-Modulated Color (单像素分时调色)** | Single LED shifts R → G → B as driving current density changes | **Porotech (UK)**: 0.26", 1280 × 720, 4.5 µm pitch (3.5 µm LED) | Time-multiplexing (分时发光) complicates CMOS drivers, color gamut, and brightness balance |

A quick detail worth highlighting on the spec sheets, no need to read if you don't want to deep dive.

1. **Mass Transfer (巨量转移)** works great for large TVs or smartwatches where chips are tens of microns wide, but for an AR microdisplay, cramming 640 × 480 full-color pixels means placing nearly **one million** tiny R, G, and B subpixels within a few millimeters. Moving from a 32 × 32 lab demo (1,024 pixels) to a commercial 720p panel is a completely different universe of yield math.
2. **QuantumDot Color Conversion (量子点色转换)** is clever because you only manufacture one blue LED wafer. Saphlux's **NPQD** approach etches nanopores directly into GaN to house quantum dots, improving color conversion efficiency. However, in the spec: JBD's Hummingbird quotes a **4 µm full-color pixel pitch** (because R, G, B are overlaid optically via prism), whereas Saphlux's T3 (320 × 240) quotes a **4 µm subpixel pitch** — meaning a full-color RGB pixel group may occupy significantly more area.



---



All four paths are essentially trying to work around one stubborn fact of semiconductor manufacturing: **conventionally, you cannot grow high-efficiency R, G, and B LEDs side by side on the same wafer.** To figure it out, we have to deep dive into how do we make LED.



---

## Inside a Blue GaN LED

Let's trace how a standard blue GaN LED wafer is made via **MOCVD (Metal-Organic Chemical Vapor Deposition / 金属有机化学气相沉积)**:

1. **Substrate & Nucleation**: Start with a sapphire (蓝宝石) wafer. Because GaN and sapphire have mismatched crystal lattices, engineers first grow a low-temperature (~500 °C) **25 nm GaN nucleation layer (成核层)** to bridge the lattice mismatch and lock in crystal orientation.
2. **n-GaN Layer**: Raise temperature and grow silicon-doped **n-type GaN**, which supplies electrons.
3. **Multiple Quantum Wells (MQW / 多量子阱)**: Alternately stack ultra-thin **~2 nm InGaN quantum wells** and **~12 nm GaN barriers**. When electrons and holes drop into these narrow energy "valleys," they undergo radiative recombination (辐射复合) and emit photons.
4. **p-GaN Layer**: Cap the stack with ~200 nm of magnesium-doped **p-type GaN** to inject holes from above.

![Blue GaN LED Fabrication via MOCVD Reactor and Epitaxial Layer Stack](../images/mocvd_blue_gan_workflow.jpg)

So far, you just have one giant, continuous, blanket-emitting wafer — like an uncut sheet of cake. To turn it into an addressable display with hundreds of thousands of pixels, conventional manufacturing uses **top-down dry etching (ICP-RIE plasma etching)** to carve trenches through the wafer, isolating individual mesas (像素台面).

![Top-Down Dry Etching (ICP-RIE) and the 10× Sidewall Damage Scaling Penalty](../images/top_down_dry_etching_sidewall.jpg)

Here is where physics turns brutal. High-energy plasma ions physically bombard the exposed edges of every carved pixel, leaving behind a dense layer of crystal lattice defects right along the **sidewalls (侧壁缺陷)**. When injected electrons and holes wander near those damaged sidewalls, they turn electrical energy into heat instead of light.

Now look at the simple geometry of shrinking a square pixel from **20 µm** down to **2 µm**:

- **20 µm × 20 µm pixel**: Perimeter = 80 µm, Area = 400 µm² → Perimeter-to-Area Ratio = **0.2 µm⁻¹**
- **2 µm × 2 µm pixel**: Perimeter = 8 µm, Area = 4 µm² → Perimeter-to-Area Ratio = **2.0 µm⁻¹**

A 10× shrink in side length causes a **10× explosion in the sidewall-to-area ratio**. In a 2 µm AR Micro-LED, almost the entire active region sits within a diffusion length of a plasma-damaged sidewall. External Quantum Efficiency (EQE) falls off a cliff — a classic size effect (尺寸效应) that hits red LEDs hardest of all.

---

## Stop Carving, Start Growing

Instead of **top-down etching**, what if we define the pixel positions *before* crystal growth using a patterned mask, and grow each micron-scale LED **bottom-up** directly inside its own window?

Introducing **Selective Area Growth (SAG / 选区外延)**, which is a bottom-up crystal growth strategy.

The pixels will not only form **atomically smooth, natural crystal facets** free of plasma-etch damage, but also control the geometry of those windows lets a single MOCVD run grow **red, green, and blue emitters side by side on one wafer**. 

---

*Next up in this series:* **[AR Glasses MicroLED Display II — Selective Area Growth & The Physics of Growing RGB](./ar_microled_2_selective_area_epitaxy.html)**
