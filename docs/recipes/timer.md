# Two-control countdown

Use a native countdown for elapsed time. The following document is a working starting point.

```json
{"schemaVersion":1,"id":"focus-break","name":"Focus","supportedFamilies":["small","medium"],"inset":10,"actions":{"play":{"timer":{"key":"focus","operation":"toggle","seconds":1800}},"reset":{"timer":{"key":"focus","operation":"reset"}}},"layout":{"type":"vstack","spacing":6,"style":{"alignment":"center"},"children":[{"type":"timer","value":"focus","style":{"size":32,"weight":"bold"}},{"type":"progress","value":"0","bindings":{"fraction":{"timer":"focus","reading":"progress"}}},{"type":"hstack","spacing":6,"children":[{"type":"button","value":"Play / II","action":"play","style":{"width":60,"height":32}},{"type":"button","value":"Reset","action":"reset","style":{"width":60,"height":32}}]}]}}
```

Use [image motion](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/recipes/motion.md) for a timer-driven mask. For phases that change on widget updates use minuteProgress. A text metric with expression {"timer":"focus","reading":"elapsedMinutes"} and digits 0 displays completed minutes through {{metric.value}}. To change one control label use a button with one child stack containing text children filtered by visible bindings for running and its inverse. See [readings](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/time.md), [binding expressions](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/expressions.md) and [artwork](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/design.md).

At 0, 15, 30, 45 and 60 seconds expect minuteProgress 0, 0.25, 0.5, 0.75 and 0. Pause stops the timer and all dependent art. After 1800 seconds expect elapsedMinutes 30, minuteProgress 1, completed 1 and zero remaining. Keep the final state readable if the decorative layer is hidden. Always disclose that the iPhone Home Screen may skip intermediate frames. No automatic alarm.

### Editable duration

In WidgetKitty 0.12 build 15 or later, include these top-level fields for a user-adjustable countdown.

```json
{
  "controls": ["name"],
  "preferences": [{"type":"integer","key":"duration","title":"Session length (min)","minimum":1,"maximum":60,"value":"30"}],
  "actions": {
    "play":{"timer":{"key":"focus","operation":"toggle"}},
    "restart":{"timer":{"key":"focus","operation":"start","minutesOption":"duration"}}
  }
}
```

Use `{{metric.value}}/{{option.duration}}` with elapsedMinutes. Verify 1, 25 and 60 minutes including restart and completion. Choose a fixed seconds declaration when the duration must stay locked.

See [Pomodoro](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/pomodoro.json) for a configurable 30-minute default, [Frame Animation](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/recipes/motion.md) and separate Small and Medium layouts. Its artwork and visible countdown read the same clock. Pause freezes both. Restart starts a full session immediately.
