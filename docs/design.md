# Layout and artwork

Start with a sketch in points. The web preview uses small 158 × 158, medium 338 × 158, large 338 × 350 and XL 720 × 350. Native dimensions vary. Leave room for smaller phones. Subtract twice inset (default 16) and include padding, borders, every gap and fixed child frame. Avoid filling the last point. Check both axes.

A labelled button defaults to 76 × 36. Two defaults plus 6 spacing need 158 points. At inset 14 on small, only 130 are available. Choose widths such as 58 and height 32, or use one tappable illustration and a reset button. Set width and height on custom buttons for a predictable hit area. Use explicit heights for images, test longest labels, keep contrast in both themes and provide meaningful labels on custom controls.

Draw requested subjects. For scalable artwork use an images dictionary entry starting with <svg viewBox="0 0 100 100"> and closed with </svg>. Use direct circle, ellipse, rect or path children with solid #RRGGBB fills. Paths use absolute M L Q C Z. No scripts, stroke, groups, masks, embedded images or external references. See [SVG limits](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/widget-spec.md#graphics-and-placement) and [Orbit](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/orbit.json). Use a zstack with circles the same color as a flat background for cutouts, or switch between named frames. Constrain the stack and all overlays.

Choose a changing property first. Bind scale, opacity, rotation, width, visible or sprite frame to a numeric expression. Then add transition on the changing node, e.g. {"effect":"scale","duration":0.25,"curve":"snappy"}. Numeric is text-only. Home Screen updates are sampled. Transitions do not run a clock.
