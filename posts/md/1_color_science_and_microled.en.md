<img src="./../images/micro_led.png" alt="micro_led" style="zoom:30%;" />

MicroLED has long been regarded as the ultimate form of display technology.

Both traditional LCD panels and the increasingly ubiquitous OLED displays come with inherent physical limitations:

* LCD displays rely on a white LED backlight, using a Liquid Crystal Polymer layer to modulate brightness and RGB color filters to produce color. By design, this means they cannot render true blacks and inevitably suffer from light leakage.

* OLED displays get much closer to the ideal: every pixel emits light independently and can be turned completely off, delivering true blacks without needing a backlight and allowing ultra-thin form factors. However, the organic emissive materials have a finite lifetime, and sustaining high brightness easily leads to burn-in.

By contrast, MicroLED is conceptually simpler: an array of micron-scale inorganic LEDs. It combines the picture quality and infinite contrast of OLED with the long lifetime and extreme brightness of LCD.

Yet there is still a long road before MicroLED reaches true mass production. For large-format displays, **mass transfer** throughput and yield remain major bottlenecks; for compact AR/VR microdisplays, figuring out how to epitaxially grow RGB LEDs simultaneously on a single wafer—and how to keep red LED efficiency high—remains a fundamental material and process challenge.

Even OLED remains expensive today, and MicroLED costs even more.

In the final stage of large-scale manufacturing, **how to make millions of microscopic light emitters render accurate, uniform, seamless color** determines whether this technology can truly cross into the consumer market.

### I. The "Physical Disaster" of Shrinking to Micron Scale

In conventional LED or OLED manufacturing, even as pixels shrink, mature processes or forgiving emission physics keep brightness and color variation within manageable bounds. In MicroLED, the physics changes fundamentally:

1. **Wavelength Shift**: Because epitaxial wafers inevitably exhibit microscopic fluctuations in alloy composition and internal stress during growth, LED dies cut from different regions of the same wafer emit at slightly different wavelengths. Even if you drive two red or blue chips with the exact same current, their spectral output naturally differs.
2. **The Size Effect**: Once chip dimensions shrink below 10 µm—or even 5 µm—losses caused by **sidewall damage** skyrocket. This not only causes External Quantum Efficiency (EQE) to plummet, but also introduces wide random variation in efficiency from pixel to pixel. Red LEDs suffer the most: due to material properties, AlGaInP-based red chips (though InGaN red is also being explored) are far more severely degraded by the size effect than InGaN-based blue and green chips, creating the notorious low-efficiency red MicroLED bottleneck.
3. **Mass Transfer**: Millions—or tens of millions—of micron-scale emitters must be transferred onto a backplane with extreme precision. Any slight mechanical offset, poor electrical contact, or residual stress immediately turns into luminance and chromaticity artifacts once lit. Synthesizing a monolithic RGB array directly on a single substrate (**Monolithic Growth**) is the fundamental path to eliminating this step altogether.

### II. What Is Mura? The Blemish of Display Quality

When all of these physical variations accumulate in front of the viewer's eyes, the result is **Mura** (visual non-uniformity).

Light up an uncalibrated MicroLED panel and it looks like a blotchy canvas: some patches appear brighter, others dimmer; some regions lean reddish, others greenish. These visual smudges caused by the panel's intrinsic physical non-uniformities are Mura. On a static test pattern they merely look distracting, but across full-motion video or solid color fields they completely destroy the refined look a display should have.

### III. Color Science

Through **Color Science** and digital calibration, we can tackle this problem effectively. Color science studies how the human visual system perceives light and color, allowing us to answer three core engineering questions:

- Which kinds of luminance and chromaticity deviations is the human eye most sensitive to?
- How can we describe the spectral behavior of MicroLED emitters in precise mathematical language (color spaces and physical models)?
- How can algorithms align every single pixel in both brightness and color without sacrificing the display's dynamic range?
