# Two-control countdown

Use a native countdown for elapsed time. The following document is a working starting point.

```json
{"schemaVersion":1,"id":"focus-break","name":"Focus","supportedFamilies":["small","medium"],"inset":10,"actions":{"play":{"timer":{"key":"focus","operation":"toggle","seconds":1800}},"reset":{"timer":{"key":"focus","operation":"reset"}}},"layout":{"type":"vstack","spacing":6,"style":{"alignment":"center"},"children":[{"type":"timer","value":"focus","style":{"size":32,"weight":"bold"}},{"type":"progress","value":"0","bindings":{"fraction":{"timer":"focus","reading":"progress"}}},{"type":"hstack","spacing":6,"children":[{"type":"button","value":"Play / II","action":"play","style":{"width":60,"height":32}},{"type":"button","value":"Reset","action":"reset","style":{"width":60,"height":32}}]}]}}
```

For repeating visual phases use minuteProgress. A text metric with expression {"timer":"focus","reading":"elapsedMinutes"} and digits 0 displays completed minutes through {{metric.value}}. To change one control label use a button with one child stack containing text children filtered by visible bindings for running and its inverse. See [readings](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/time.md), [binding expressions](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/expressions.md) and [artwork](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/design.md).

At 0, 15, 30, 45 and 60 seconds expect minuteProgress 0, 0.25, 0.5, 0.75 and 0. Pause stops the timer and all dependent art. After 1800 seconds expect elapsedMinutes 30, minuteProgress 1, completed 1 and zero remaining. Keep the final state readable if the decorative layer is hidden. Always disclose that the iPhone Home Screen may skip intermediate frames. No automatic alarm.

See [Pomodoro](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/pomodoro.json) for a 30-minute clock with four bites per minute, an illustrated completion state and a restart control.
