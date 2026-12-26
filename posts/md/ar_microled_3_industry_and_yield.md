After walking through the optical compromises of three-panel prisms ([Part 1](./ar_microled_1_full_color_routes.html)) and the elegant crystal-growth physics of Selective Area Epitaxy ([Part 2](./ar_microled_2_selective_area_epitaxy.html)), it is easy to get swept up in the beauty of the semiconductor physics.

Growing red, green, and blue emitters side by side in a single epitaxy run *looks* like checkmate for AR displays.

Yet in hardware engineering, there is an unforgiving canyon between **"we lit up RGB on one wafer in the lab"** and **"we can ship a million bright, color-accurate AR glasses at a consumer price."** In this final installment, let's map out who is leading the industrial push in 2025–2026, learn how to read Micro-LED press releases without getting misled by headline specs, and confront the brutal yield math of mass production.

---

## The 2025–2026 Industry Map: Who Is Betting on Monolithic SAE?

Selective Area Epitaxy is no longer confined to university cleanrooms. Several heavyweight tech giants and specialized epiwafer/microdisplay players have publicly planted their flags along this route:

### 1. Google × Raxium × Magic Leap
Back in **May 2022**, Google quietly acquired **Raxium** — the startup behind the single-run pyramid-pinch-off SAE patent (`WO 2021163231 A1`) we dissected in Part 2 — specifically for its monolithic Micro-LED technology. Fast-forward to **October 2025**: Google and **Magic Leap** jointly showcased a next-generation AR glasses prototype built around a Raxium Micro-LED light engine. True to deep-tech hardware form, neither company disclosed the exact epitaxy recipe powering the prototype, keeping the industry guessing how closely their production stack tracks the original 2021 patent.

### 2. Aledia (France) — Native RGB on Silicon Nanowires
In **April 2026**, French Micro-LED pioneer **Aledia** unveiled a striking milestone: a **silicon-based nanowire epiwafer (硅基外延晶圆)** delivering **native red, green, and blue emission in a single growth run** — without quantum dots.
- Nanowire diameters sit in the **100–400 nm** range.
- Subpixel center-to-center pitch reaches **2.5 µm**, translating to a **5 µm full-color pixel pitch** (200 full-color pixels per millimeter!).
- Growing directly on **large-diameter silicon substrates** instead of sapphire is strategically huge: it opens the door to standard 200 mm / 300 mm CMOS foundry tooling and dramatically lower wafer cost per die.

### 3. Domestic Ecosystem: Guangyu Yuanxin & Enkris Semiconductor
China's Micro-LED supply chain is also actively probing the SAE path:
- **Hangzhou Guangyu Yuanxin (杭州光宇元芯)**: Pursuing the selective-area / nanowire monolithic route; reports in **December 2026** noted verification of a blue device matrix — an essential building block on the march toward full-color arrays.
- **Enkris Semiconductor (苏州晶湛半导体)**: In **November 2026**, this leading GaN epiwafer supplier announced an **InGaN red Micro-LED array grown via Selective Area Epitaxy**, signaling that upstream epiwafer foundries are now investing seriously in monolithic red GaN growth.

---

## Reading Micro-LED Spec Sheets Like an Engineer (别被新闻稿带偏了)

One of the sharpest takeaways from Dr. Cao's lecture isn't about semiconductor physics at all — it's about **technical literacy when reading industry announcements**. Micro-LED PR is full of genuinely impressive numbers that are dangerously easy to misread side by side. Two concrete examples from the current landscape:

### Trap 1: Subpixel Pitch vs. Full-Color Pixel Pitch
When comparing microdisplay density, always check *what* is being measured:
- **JBD's Hummingbird (蜂鸟, 640 × 480)** quotes a **4 µm pixel pitch** — and because three monochrome panels are optically combined through a prism, each 4 µm spot is a **complete full-color pixel**.
- **Saphlux's T3 (320 × 240)** also quotes **4 µm** — but that is the **subpixel pitch (子像素间距)**. Since a single full-color pixel needs multiple subpixels grouped laterally, the effective full-color pitch is twice as wide (4× the area). Same "4 µm" headline number, totally different spatial resolution.

### Trap 2: Don't Conflate Cross-Material Uniformity Metrics
Around Enkris Semiconductor's **November 2026** updates, a stunning wavelength uniformity metric circulated: **wavelength standard deviation σ < 0.2 nm**. That is razor-sharp uniformity — *except* that specific `σ < 0.2 nm` figure was measured on **AlGaInP red epiwafers grown on 6-inch GaAs substrates**, **not** on the SAE InGaN red array!

Mixing those two numbers together is a classic apples-to-oranges trap. AlGaInP on GaAs is a mature, lattice-matched red material system (though it suffers badly from size-effect efficiency drop below 5 µm). By contrast, growing **high-Indium InGaN red** via SAE faces a stubborn thermodynamic headache: **Indium clustering / phase separation (铟聚集)**. Because Indium nitride and Gallium nitride don't like mixing evenly at high Indium fractions, localized Indium-rich pockets form inside the quantum wells. Wherever Indium distribution fluctuates, emission wavelength fluctuates too — broadening the spectrum and introducing pixel-to-pixel chromaticity drift across the wafer.

---

## The Real Boss Fight: Wafer Yield, Mura, and the Outdoor Sunlight Test

Suppose your R&D team clears every physics hurdle we've discussed so far: no prism alignment, zero plasma sidewall damage, single-run native RGB on one wafer. Are you ready to ship AR glasses?

Not even close. Now the factory spreadsheet takes over (厂家得算一笔账).

On a single silicon or sapphire wafer, you fabricate dozens or hundreds of microdisplay dies side by side. To ship a commercial product, every single die must pass a ruthless three-part inspection:

1. **Brightness uniformity (亮度均匀性)**: No dim zones or hot spots across the active area.
2. **Color / wavelength uniformity (颜色均匀性)**: Red must be the *same* red, green the *same* green, and blue the *same* blue — not just within one die, but across the entire wafer. This ties directly back to my [first post on Color Science and Mura](./1_color_science_and_microled.html): whatever physical non-uniformity epitaxy leaves behind, Demura calibration algorithms have to fix — and calibration always eats into dynamic range and headroom.
3. **Dead-pixel count (坏点率)**: Even a handful of dead or stuck subpixels inside a 0.13-inch display sitting millimeters from the human eye ruins the visual experience.

The number of **known-good dies per wafer (合格屏数量)** directly determines the cost of each AR light engine. If wafer yield is 20% instead of 80%, your display cost quadruples overnight — regardless of how brilliant the underlying epitaxy patent is.

And finally, there is the **outdoor test (户外试戴终极考验)** that separates tech demos from real consumer products. Put the glasses on and walk onto a sunlit street:
- Can the white navigation arrow stay **blindingly bright and neutrally white** against midday sunlight from start to finish?
- Does it stay free of **color fringing**, thermal wavelength drift, and excessive battery drain?
- Can all of that fit inside eyewear light enough that you actually *want* to wear it for eight hours?

---

## Wrapping Up

Looking back across all three parts, the journey of AR full-color Micro-LED is a textbook example of how deep-tech hardware evolves:

- **Part 1** showed why the optical workaround (三片合光) forces impossible 4 µm mechanical tolerances, and why top-down etching collapses under the 10× sidewall-to-area penalty at micron scale.
- **Part 2** showed how Selective Area Epitaxy flips the game bottom-up — using crystal facet kinetics, staggered trenches, and nanoscale adatom physics to coax native R, G, and B from a single wafer.
- **Part 3** showed that while Google/Raxium, Aledia, Enkris, and others have pushed monolithic SAE from papers into real wafers and prototypes, the decisive battleground is now **high-In red efficiency, wafer-level chromaticity uniformity, and good-die yield**.

Once monolithic full-color Micro-LED clears that yield threshold, AR glasses won't just get thinner and cheaper — the light engine itself will finally disappear into the frame, letting the digital world blend seamlessly into the physical one.

---

*Source & Credit: This 3-part study note series was synthesized from Dr. Cao's excellent Bilibili technical breakdown: [AR眼镜怎么实现全彩？选区外延, 一片晶圆长出红绿蓝Micro-LED (BV1z3yAzBEXb)](https://www.bilibili.com/video/BV1z3yAzBEXb/).*
