# Numeric expressions and bindings

Expressions are data-only JSON trees. A node may bind a property to readings, local counters, clock components or arithmetic. The renderer evaluates each tree at the current entry date. Bindings cannot start timers, send requests, write data or access undeclared sources.

## Inputs

Use one of these forms for each operand.

| Object | Result |
| --- | --- |
| `{"timer":"focus","reading":"minuteProgress"}` | [Timer readings](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/time.md) in seconds, fractions or flags |
| `{"constant":3.5}` | A finite literal |
| `{"state":"cups"}` | A declared state field including decay and reset |
| `{"clock":"hour"}` | Local hour 0–23. Also minute, weekday, day, month or yearProgress. Weekday follows Calendar.current. Year progress is a fraction. |
| `{"source":"speed"}` | A connected numeric scalar, the first series value or a boolean as 0 or 1 |
| `{"source":"speed","index":2}` | Third series value |
| `{"source":"speed","operation":"mean"}` | Series reduction using first, last, min, max, sum, mean, delta or change |
| `{"item":true}` | Current repeated row value |
| `{"source":"wind","matchRow":true}` | First point of another series matching this row's label exactly. Use distinct labels such as timestamps. |

Each operator accepts an args array of fixed length. Unary operations are floor, ceil, round and abs. Binary operations are add, sub, mul, div, min, max, lt, lte, eq, gt, gte, and, or and coalesce. Comparisons return 0 or 1. Nonzero is true. The ternary if uses a condition followed by the true and false results. Only the selected branch is evaluated.

The maximum depth is six and each tree may contain at most 32 objects including leaves. The document byte and nesting limits still apply. Missing data, out-of-range indices, division by zero and results outside ±10¹² produce no value. Operations require available inputs except coalesce, which selects the first available value, and if, which only needs its condition and selected branch.

## Outputs

A text metric may set expression instead of source and operation. Formatting, currency, digits and threshold rules still apply. Missing results display an em dash.

```json
{
  "type": "text",
  "value": "Clay {{metric.value}} g",
  "metric": {
    "expression": {"op":"mul","args":[{"state":"grams"},{"constant":0.6}]},
    "digits": 1
  }
}
```

Set bindings to an object with 1–12 entries. Numeric style bindings override the base style and matched style case, clamped to the existing property limits. Missing values retain the underlying style. Supported properties are width, height, size, padding, radius, opacity, stroke, tracking, offsetX, offsetY, rotation, scale and paired positionX and positionY on direct zstack children. Both coordinates must resolve before either applies.

- visible requires a nonzero result and all existing visibility checks. Missing results hide the node.
- fraction overrides progress, gauge or meter in the range 0–1. A static value is still required as a fallback.
- frame overrides the index of a named sprite on an image node. Fractions truncate toward zero, and indices clamp to the available frames. A missing result retains the state-selected frame.
- paintCases contains 1–8 ordered overrides. The first nonzero when expression sets one or more of color, background and border. Metric threshold foreground colors still take precedence.

```json
{
  "type":"progress",
  "value":"0",
  "bindings":{"fraction":{"source":"spent"}},
  "paintCases":[
    {"when":{"op":"gt","args":[{"source":"spent"},{"source":"target"}]},"color":"red"}
  ]
}
```

## Interactive graphics

A path node strokes an array named path with 2–32 commands. Start with M. Each command requires cmd and args. Use pairs of normalized x and y expressions clamped to the frame. M and L take two operands, Q takes four, C takes six, and Z takes an empty array. A missing operand suppresses the path. Set style width, height, color and stroke.

A button may include one child, including a stack. Give the button a value for its accessible name. Nested interactions are forbidden. A button requires one local action or one named destination. A link may declare a destination. These IDs contain no URLs. Imported documents cannot grant access to external targets.

See fixtures [072](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/072.json), [092](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/092.json) and [095](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/095.json) for the budget indicator, recipe scaling and adjustable profile.
