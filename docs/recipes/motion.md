# Timer-driven image masks

WidgetKitty 0.13 adds two closed options for an image node's optional `motion` object. Use [the timer recipe](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/recipes/timer.md) to create the clock first. Use the same timer key for the illustration, digits and controls. A key names the timer inside a rule. The ID of the button action can differ.

| User request | Select | Result |
| --- | --- | --- |
| Fill a route, tank or chart over a session | `{"type":"progressMask","timer":"trip","direction":"fill"}` | Reveals the image from the left over the full duration |
| Empty a battery or consume a bar | `{"type":"progressMask","timer":"trip","direction":"drain"}` | Hides the image from the right over the full duration |
| Eat an illustration and replace it each minute | `{"type":"frameAnimation","timer":"trip","preset":"bite"}` | Repeats a bundled bite sequence every 60 elapsed seconds |
| React once to a tap or value change | [Transition](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/widget-spec.md) | Short animation on a data update |

Use up to four masked images per family layout, counting expanded rows. Keep image dimensions explicit. Supply a static local PNG or the [supported SVG subset](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/design.md). For recoloring, use `currentColor` in SVG fill and set image style.color to a palette role or a color preference such as `@fruit`. Do not supply fonts, scripts, frame URLs, custom frame arrays, SVG animation elements, fps, speed or period. Only the listed combinations are valid.

## Progress Mask

Use two aligned copies of the same art in a ZStack. Tint the base for the unfilled track. Apply motion only to the foreground. The sweep measures horizontal position in the image box. Vertical segments appear all at once and loops can fill in several places. Use a left-to-right curve when the user expects a route to advance in order.

```json
{
  "schemaVersion": 1,
  "id": "ridge-session",
  "name": "Ridge",
  "supportedFamilies": ["small", "medium"],
  "inset": 8,
  "images": {
    "ridge": "<svg viewBox='0 0 120 48'><path fill='currentColor' d='M0 37 Q18 6 30 18 C52 41 55 2 72 4 Q80 4 90 23 Q99 40 120 16 L120 23 Q99 47 86 28 Q76 11 72 11 C55 9 52 48 30 25 Q18 13 0 44 Z'/></svg>"
  },
  "actions": {"play":{"timer":{"key":"trip","operation":"toggle","seconds":120}}},
  "layout": {"type":"vstack","spacing":6,"style":{"alignment":"center"},"children":[
    {"type":"zstack","children":[
      {"type":"image","value":"ridge","style":{"width":128,"height":52,"color":"#45556D"}},
      {"type":"image","value":"ridge","style":{"width":128,"height":52,"color":"#FFAF30"},"motion":{"type":"progressMask","timer":"trip","direction":"fill"}}
    ]},
    {"type":"timer","value":"trip","style":{"size":22,"height":26}},
    {"type":"button","value":"Play / Pause","action":"play","style":{"height":34,"width":120,"radius":16,"size":13,"background":"blue","color":"white"}}
  ]}
}
```

## Frame Animation

Use [Pomodoro](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/pomodoro.json) as the reference tested on iPhone 11 Pro with 0.13 build 17. A single SVG stays in place. A scalloped edge crosses it for 57 seconds, then a circular opening reveals the next image from the center. A whole-minute session ends on a fresh illustration. Prefer a duration in whole minutes for this preset. For custom character movement, explain that the current preset library only provides bite. Ask before substituting it.

The frame clock starts at play and retains its fractional position on pause. Resume continues from there. Restart returns to the beginning. Keep the timer and accessible controls outside the mask. Verify idle, play, pause around 15 seconds, resume, 57–60 seconds, completion and restart. Recheck the second size. Test fill at half time and drain at zero remaining.

On iOS 18 and later, Frame Animation uses system time text with hundredths and a bundled font. The 6,000 positions do not guarantee 100 frames per second. iOS 17 uses sampled positions. Progress Mask uses a system time-based progress view. Reduce Motion and reduced luminance show the unmasked illustration. WidgetKit can delay or skip updates. Browser previews approximate the paths. Verify actual motion on a visible iPhone Home Screen before claiming playback.
