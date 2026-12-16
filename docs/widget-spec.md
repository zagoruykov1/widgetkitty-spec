# Widget JSON v1

Use a UTF-8 object with unique keys. See the [schema](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Schemas/widget.schema.json) and [reference example](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/pomodoro.json). This revision extends the vocabulary while accepting original v1 documents. Older binaries may reject new fields. Unknown keys, explicit nulls and unsupported versions are rejected. Validate before persisting a migration.

## Version 0.15 Large-only layouts

Use `"supportedFamilies":["large"]` with a single `layout` and no size overrides. The [Fifteen board](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/boards.md) requires this form. Smaller instances show a size hint. The Home Screen picker still lists the shared WidgetKitty widget in multiple sizes.

## Version 0.14 stepped dial

Use the [tick preset](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/recipes/motion.md#tick-014) for a scale with a fixed pointer. The frame changes once per elapsed second when the system updates the clock. Earlier builds reject this preset.

## Version 0.13 image motion

Use [Progress Mask and Frame Animation](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/recipes/motion.md) on image nodes only. The optional motion object follows [imageMotion](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Schemas/widget.schema.json#/$defs/imageMotion). Each layout permits four expanded masks. Each reference must resolve to a declared timer. UI updates are estimates. Version 1 documents without motion keep their existing behavior.

## Version 0.12 features

See the [bounded action catalog](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/actions.md), [timer readings](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/time.md) and [manual HTTP refresh](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/connections.md). These additions retain schemaVersion 1. Older apps cannot import the new fields.

## Version 0.11 features

- [Numeric expressions, vector paths and custom button contents](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/expressions.md)
- [Timers, action history, weighing and journals](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/time.md)
- [Interactive boards](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/boards.md)
- [Calendar, travel, photos, audio and PDF libraries](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/library-sources.md)
- [Color sampling, portraits and weather controls](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/family-widgets.md)
- [Device destinations, CSV, chart layers and provider feeds](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/connections.md)

## Document

Required fields are schemaVersion (1), id (1–64 lowercase ASCII letters, digits and hyphens, beginning with a letter or digit), name (1–48 nonblank characters), supportedFamilies (large alone, or small followed by medium, optionally followed by large and then extraLarge), and layout (one node). Optional mediumLayout, largeLayout and extraLargeLayout replace the entire root per size. A missing override inherits the next smaller tree. The optional description is display metadata. A saved ID is immutable. Import creates a unique ID on collision.

Use inset for the outer margin, default 16 points, range 0–32. Optional light and dark palettes contain background, foreground, secondary and accent colors. Add gradient for a second background stop and direction (down, right or diagonal). Dark falls back to light. Without either palette, system colors apply.

Colors accept #RRGGBB and the system names listed in the schema. Element styles also accept ink, muted, accent and surface, resolved from the active palette. Fixed colors can lose contrast in alternate appearances. Prefer roles. The system can recolor or remove widget backgrounds.

## Components

Every node has type and optional style. All dimensions use points.

| Type | Input |
| --- | --- |
| vstack, hstack, zstack, grid | 1–16 children. Optional spacing from 0 to 24, default 6. ZStack overlaps in array order. Grid accepts 1–4 columns, default 2. |
| text | Single-line template value up to 180 scalars. Optional font is body, caption, headline, title, largeTitle or footnote. Set style.lines to allow wrapping. |
| symbol | SF Symbol name as value. Check availability on the target OS. |
| image | An artwork ID, @image preference or inline base64 PNG as value. Maximum 16 KiB decoded and 512 × 512 pixels. Provide width and height for predictable sizing. |
| timer | The value is a [declared countdown key](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/time.md). For timed artwork, bind [image motion](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/recipes/motion.md) to the same key. |
| path | Use 2–32 [vector commands](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/expressions.md#interactive-graphics) in path, beginning with M. |
| board | Pass a [board definition](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/boards.md) with its rule set and dimensions. |
| library | Set value to a declared [library source](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/library-sources.md) ID. The user grants access on iPhone. |
| spacer, divider | Flexible space or horizontal rule. |
| circle, rectangle, roundedRectangle | Filled shapes. Use explicit dimensions in stacks. |
| progress, gauge, meter | String value from "0" to "1" with up to six decimal places or "{{date.yearProgress}}". A state token uses current value divided by maximum. Meter accepts 2–20 segments (default 5). |
| chart | A sparkline from 2–48 static points between zero and one, or a numeric series ID. |
| button, toggle | Set value to a label and action to a rule ID. A button can use a named destination instead and can contain one noninteractive child. Toggle requires a toggle rule. |
| link | A text template that opens this layout in WidgetKitty. No imported destination URL. |

## Style

- color sets the foreground. background and optional gradient fill the frame. border draws an outline. stroke controls line width, including gauge and chart strokes.
- size, weight, design, tracking and lines configure typography. Use default, rounded, serif, handwriting or monospaced for design. See schema for allowed weights and numeric limits.
- width and height constrain the content before padding. radius clips the padded frame. opacity applies to the whole result. alignment controls frame placement and stack alignment on the relevant axis. Use leading, center, trailing, top, bottom or a corner such as topLeading.

## Transitions

In WidgetKitty 0.10+, any node can declare a transition. Omit it to preserve the platform behavior. A transition runs on a rendered change. It cannot schedule updates or loop. Static PNG previews show the final state.

```json
{
  "type": "image",
  "value": "buddy",
  "transition": {"effect": "push", "edge": "trailing", "curve": "smooth", "duration": 0.35}
}
```

- Required effect is fade, scale, move, push, numeric or none. Fade crossfades. Scale combines 75% scale with opacity. Move enters and exits on the same edge with opacity. Push enters from the specified edge and exits on the opposite edge. Numeric uses SwiftUI numericText on text nodes only. None requests no animation and takes no other options.
- Edge is top, bottom (default), leading or trailing. Only move and push accept edge.
- Duration is in seconds from 0.05 through 2, default 0.3. Curve is smooth (default), snappy, spring, linear or easeInOut.
- Visibility changes insert or remove the node. Text and sprite replacements use the chosen effect. Style changes and progress values interpolate where SwiftUI supports it with the requested curve and duration. A container can animate its layout changes. Prefer configuring individual changing children to avoid moving unrelated content.
- A reduced-motion or reduced-luminance environment requests identity transitions. WidgetKit decides whether and when to animate. See [Apple's animation guidance](https://developer.apple.com/documentation/widgetkit/animating-data-updates-in-widgets-and-live-activities).

## Graphics and placement

See [Orbit](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/orbit.json) for a complete interactive example. Direct children of a zstack can use style.positionX and style.positionY together. Both range from 0 to 1 and locate the element center inside the stack. Give the stack a size for predictable results. Later children draw above earlier ones. Style.rotation turns an element around its center by −360 to 360 degrees. Style.offsetX and style.offsetY then translate it by up to 400 points in either direction without changing sibling layout. Ancestor clipping still applies. Style.scale multiplies the rendered size around the center by 0.1–4 before rotation. Style.imageMode on an image is fit (default) or fill. Use explicit width and height for a cropped fill.

Each node may have 1–8 styleCases. The first matching entry overlays its style properties on the base style. All 1–8 conditions in when must match the same state snapshot. Supply both coordinates together and a background alongside a gradient. These rules also apply to inactive cases.

```json
{
  "type": "circle",
  "style": {"width": 42, "height": 42, "color": "orange"},
  "styleCases": [
    {"when": [{"field": "awake", "minimum": 0, "maximum": 0}],
     "style": {"color": "indigo", "scale": 0.8}}
  ]
}
```

Actions can add requires, an array of 1–8 inclusive state conditions. All must match before the action can run. Both the renderer and the store enforce the same rule. A cycle field increments its named counter and wraps maximum to zero. Combine it with set and add on distinct fields. Toggle remains exclusive. For example, `{"requires":[{"field":"awake","minimum":1,"maximum":1}],"cycle":"outfit","add":{"coins":-1}}` changes outfits only when awake and able to spend one coin. Failed conditions or insufficient balances leave every field unchanged.

The images dictionary accepts SVG up to 8192 UTF-8 bytes per image. Begin with an svg root and a four-number viewBox. It may also declare xmlns, width and height. The viewBox controls scaling. Use at most 48 direct children, each filled with #RRGGBB, currentColor or default black.

- rect supports x, y, width, height and optional rx.
- circle supports cx, cy and r. An ellipse uses cx, cy, rx and ry with positive radii.
- path supports d with absolute M, L, Q, C and Z commands. Use spaces or commas between arguments. Up to 256 commands per image.
- Coordinates are bounded to ±4096. Unsupported elements and attributes, external references, entities, scripts, XML declarations and embedded styles fail validation. The runtime validates geometry beyond the JSON Schema.

A sprite selects an image by the current integer value of a state field. Supply one frame for each value from zero through maximum, up to 16. Frames reference images directly. Recursion is forbidden. Use the sprite ID in an image node or as the backdrop. A single visibleWhen condition can be combined with visibleAny, an array of 1–8 conditions. The single condition must match and at least one array member must match when both are present.

```json
{
  "sprites": {"face": {"field": "awake", "frames": ["night", "day"]}},
  "backdropFit": false,
  "backdropOpacity": 0.65
}
```

The example fragment requires a binary awake field and two named images. Backgrounds fill and crop by default. Set backdropFit to true to show the full image with the palette behind it. A private photo chosen in the editor overrides the backdrop locally. Removing it restores embedded artwork. The user photo never travels with the definition.

## Values and bounds

The local Gregorian calendar and entry instant determine {{date.year}}, {{date.yearProgress}} (elapsed fraction), {{date.yearProgressPercent}} (truncated to one decimal) and {{date.daysRemaining}} (days after today through December 31). A document with eventDate in YYYY-MM-DD format may use {{event.date}} and {{event.days}} (signed calendar days). A quotes array of 1–32 short strings enables {{daily.quote}}, rotating by local day. Replacement text is literal.

The runtime enforces additional constraints beyond JSON Schema, including calendar validity, required data for tokens, image headers and limits of 32768 bytes, 24 container levels, 8 layout levels and 64 combined nodes. Remote data requires a connection. No script evaluation, imported tokens or arbitrary actions.

## Author-provided controls and artwork

### Personalization on iPhone

From 0.12 build 15, use `controls` to list built-in fields exposed in the personalization form. Allowed values are `name`, `background` (local photo, scaling and opacity), `eventDate` and `quotes`. Each may occur once. Date and quote controls require the corresponding content. An empty list hides all four. Omitting the list preserves the previous defaults. A previously saved local photo remains manageable. This list affects presentation only. Connection consent, action destinations and preview controls remain available independently.

Expose additional fields only through `preferences`. Supported types are text, choice, color, image and integer. Omit a preference for a fixed value. The integer wheel requires inclusive integer bounds `minimum` and `maximum` within ±1000000, at most 1440 consecutive values and a canonical decimal string `value` within those bounds. Put units in the title. Display the selection with `{{option.key}}`. For a [configurable timer](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/time.md), reference the same key with `minutesOption`. Preferences do not grant any device permissions.

The optional preferences array has up to 16 unique keys. Each entry contains key, title, type and value. Text fields and choice pickers supply {{option.key}} in text. A choice requires a list of choices. Color values bind using @key in palettes and element colors. Image options select a name from choices in the document's images or sprites and bind with @key in image values or backdrop. Each image dictionary entry maps a short ID to inline base64 PNG or an SVG string. Keep at most 12 images and sprites combined. Use backdropOpacity (0–1) over the palette background. See [Star](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/star.json) for a complete document.

## Local state and actions

Declare up to 24 state fields. Each has an initial integer and maximum from 1 through 1000000. Values stay in the inclusive range from zero through maximum. A field may have a daily reset to initial at local midnight or decaySeconds between 300 and 31536000. Each elapsed interval removes one unit. Changing a field restarts its interval. Optional labels supply a literal string for each possible value starting at zero, up to 64 strings.

Declare up to 32 actions by ID. An action can add signed integers and set absolute values on disjoint fields, or toggle one field whose maximum is one. If a cost exceeds the available amount the whole operation is unavailable. Positive additions saturate. No-op controls are disabled. The optional message becomes the latest response. A minimal rule set looks like this.

```json
{
  "state": { "cups": { "initial": 0, "maximum": 8, "daily": true } },
  "actions": { "drink": { "add": { "cups": 1 }, "message": "Logged" } },
  "layout": {
    "type": "vstack",
    "children": [
      { "type": "text", "value": "{{state.cups}} / 8" },
      { "type": "meter", "value": "{{state.cups}}", "segments": 8 },
      { "type": "button", "value": "Drink", "action": "drink" }
    ]
  }
}
```

This fragment requires the normal v1 metadata. The [complete habits example](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/daily-habits.json) also includes toggles. Templates accept {{state.key}}, {{percent.key}}, {{label.key}}, {{until.key}}, {{age.days}} and {{action.message}}. Until estimates the time a decaying field reaches zero. Age starts at day one on creation. Before the first action, initialMessage is used. Values are substituted once. Any node can have visibleWhen with field, minimum and maximum, inclusive.

## Transfer

Files and Paste accept a UTF-8 widget JSON document or a .widgetkitty JSON package. A package has exactly three fields. `packageVersion` is 1, `widget` is the v1 widget without images and `assets` is the images dictionary keyed by asset ID, empty if unused. Reject duplicate keys, unknown versions and embedded widget.images. The envelope may occupy up to 65536 bytes. Merge assets into images before normal validation including the 32768-byte limit. IDs and appearance settings travel with the document. Local activity, background photos, credentials and grants stay on the device.

A single QR contains raw JSON or `WK1:` followed by standard base64 of raw DEFLATE-compressed widget JSON. Writers split WK1 strings over 2800 bytes into consecutive 1800-byte ASCII chunks, with a shorter final chunk if needed. Send each as `WK2:<id>:<index>:<count>:<chunk>`. The ID is the first 12 bytes of SHA-256 over the full WK1 string in lowercase hex. Index starts at 1 and count is 2–25. Split only on the first four colons. Accept matching duplicates and arbitrary order. Verify the digest before bounded decompression and validation. The digest detects corruption and does not authenticate the author.

## Local connections

The optional sources object maps up to eight valid document-style IDs to input declarations. Each needs a label of 1–40 Unicode scalars, a type and a valueType. See [Commute](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/commute.json) and [Today](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/today.json).

| type | valueType | Meaning |
| --- | --- | --- |
| shortcut | text, number, boolean, date | One literal string supplied to Update Widget Data and validated as the requested type |
| eventsToday | number | Events overlapping the local day across accessible calendars |
| remindersToday | number | Incomplete reminders due today across accessible lists |
| battery | number | Last sampled battery percentage, 0 to 100 |
| library | text | [Device libraries](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/library-sources.md) expose typed content through a library node keyed by source ID. |

Only text nodes accept `{{sources.minutes}}` and `{{updated.minutes}}` for a declared key such as minutes. The second token shows a localized timestamp. Missing values and previous-day counts render as an em dash. Shortcuts accepts up to 256 UTF-8 bytes before trimming. Text must be nonempty without control characters. Numbers accept an optional minus, 1–12 digits and up to eight fractional digits after a dot or comma. Boolean values use lowercase true or false. Dates use YYYY-MM-DD. Tokens in input values remain literal.

A layout never grants access by itself. Each connection is local to the saved layout. Copies start disconnected. Changing a source definition revokes its binding on save. Exports omit received data and connection identifiers. Never put secrets into labels or preferences. The optional shortcut button belongs to the system widget configuration and cannot be assigned by JSON.

## HTTPS JSON sources

Up to four of the eight sources can have type `http`. See [Swift Stars](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/swift-stars.json). A request is required for this type and forbidden on all others.

| Request property | Contract |
| --- | --- |
| url | Fixed HTTPS URL, up to 1024 ASCII bytes, lowercase DNS host and default port. Include public query parameters in the URL. No user info, fragment or interpolation. |
| path | 1–12 dot-separated keys or zero-based array indices, up to 160 ASCII bytes. For example, `items.0.title`. Keys may contain letters, numbers, underscores and hyphens. |
| interval | 900–86400 seconds between automatic attempts. |
| timeout | Optional 2–10 seconds, default 6. |
| language | Optional Accept-Language such as en or ru-RU. Accept is application/json. |
| bearer | Optional Boolean. When true, the host requires a separate token before connecting. |

The default response must be UTF-8 JSON, at most 128 KiB and 32 nested containers. For scalar sources, select a JSON number for number, a Boolean for boolean, or a string for text and date. The same scalar limits as Shortcuts apply. Missing or null fields, malformed values, timeouts and non-2xx responses leave the last good sample intact. Use the updated token to show its age. Connection diagnostics distinguish an empty field from transport and type errors.

URLs including query strings are public parts of exports. Never put credentials or private data in them. Arbitrary headers, local IP endpoints, plain HTTP, redirects and writes are unsupported.

## Numeric series, rows and formatting

See [Tyumen Forecast](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/tyumen.json). One HTTP number source can select an array. This requires an explicit request.series declaration. The host shows the selected fields before approval. Changing the projection requires a new grant.

```json
{
  "type": "http",
  "label": "Readings",
  "valueType": "number",
  "request": {
    "url": "https://example.org/readings",
    "interval": 3600,
    "path": "items",
    "series": {"valueKey": "amount", "labelKey": "name", "limit": 12}
  }
}
```

- Use path $ for a top-level array. For numeric arrays, omit valueKey. Optionally select a parallel array of strings from the response root with labelsPath. For object arrays, use valueKey and optionally labelKey for direct fields. Default labels are one-based positions.
- The limit selects the first 2–48 available samples in response order. An empty array fails. Each selected value must be finite with magnitude at most 10¹². Labels are literal strings of 1–48 UTF-8 bytes without control characters. Parallel arrays must have equal lengths. The encoded projection must fit in 6 KiB. Failed updates preserve the previous sample set.
- A series exposes its first numeric value through the normal source token. Use {{refreshed.temp}} for the device-local fetch time. For labels shaped like YYYY-MM-DDTHH:mm, {{start.temp}} and {{end.temp}} show the first and last HH:mm in the source clock. Unsupported times display an em dash.
- Set chart.series to a source ID instead of providing points. The sparkline scales the minimum and maximum to the chart bounds. Constant series render at mid-height. Fewer than two points show a placeholder.
- A vstack, hstack or grid can set rows to an object containing source and limit (1–8). Supply one child as the row template. Inside it, use {{item.label}}, {{item.value}} or {{item.time}}. Nesting repeats is forbidden. Maximum expansion counts toward the 64-node total across all layouts.
- A text node can include {{metric.value}} and a metric object. Set source to a numeric source ID, or omit it inside a row to format the current point. A series supports first, last, min, max, sum, mean, delta (last minus first) and change (delta divided by the absolute first value). A zero denominator or missing data displays an em dash.
- Optional format is number, percent (1 means 100%) or currency (requires a three-letter uppercase currency code). Digits range from 0 to 6, defaulting to 2 for currency and 0 otherwise. Rendering follows the device locale. Supply both threshold and belowColor to override the foreground below a numeric threshold. The ordinary style applies at or above the threshold.

```json
{
  "type": "text",
  "value": "{{metric.value}}",
  "metric": {
    "source": "readings",
    "operation": "change",
    "format": "percent",
    "digits": 1,
    "threshold": 0,
    "belowColor": "red"
  },
  "style": {"color": "green"}
}
```
