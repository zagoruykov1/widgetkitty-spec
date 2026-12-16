# Timers, local records and random choices

A timer node uses a named local countdown. Declare exactly one duration per key on start or toggle. The key starts with a lowercase ASCII letter and contains up to 32 ASCII letters, digits or underscores. A layout supports eight timers. Start declares a duration. Toggle may declare one. All other operations omit both duration fields. Choose exactly one of `seconds` (a fixed integer from 1 through 86400) or `minutesOption` (the key of an integer preference whose entire range lies within 1–1440). Changing the duration on save clears only timers whose duration changed, including paused sessions. Cancel preserves the saved duration. See the [timer recipe](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/recipes/timer.md).

```json
{
  "actions": {
    "begin": {"timer": {"key": "rest", "operation": "start", "seconds": 180}},
    "hold": {"timer": {"key": "rest", "operation": "pause"}},
    "continue": {"timer": {"key": "rest", "operation": "resume"}},
    "clear": {"timer": {"key": "rest", "operation": "reset"}}
  },
  "layout": {"type": "timer", "value": "rest"}
}
```

Start always restarts the full duration. Pause freezes the remaining time. Resume sets a new deadline. Reset returns to the idle display at full duration. An expired timer reads zero. Timer text uses a SwiftUI date interval on the Home Screen, so updating the digits requires no per-second requests. There is no alarm, automatic action or guaranteed redraw of surrounding controls at expiry.

See [timer-driven masks](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/recipes/motion.md) for image animation between timeline updates.

### Timer readings in 0.12

Use {"timer":"rest","reading":"progress"} as a numeric expression in bindings, metrics, path coordinates or paint cases. Reading identifiers are case-sensitive. Each timer needs its own declared duration.

| Reading | Meaning |
| --- | --- |
| remaining | Whole seconds left, rounded up |
| elapsed | Duration minus remaining |
| elapsedMinutes | Whole minutes elapsed |
| progress | Elapsed divided by duration, 0 to 1 |
| minuteProgress | Seconds into this minute divided by 60, resets on minute boundaries and reaches 1 at completion |
| running, paused, completed | Numeric flags, each 0 or 1. All zero when idle |

Toggle starts an idle or expired timer, pauses a running one and resumes a paused one. Reset clears the flags and restores the original duration. Use [the timer recipe](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/recipes/timer.md) for a complete two-button example. An active interactive app preview samples once per second. Home Screen timer digits and a progress node directly bound to total progress use system time views. Other bindings depend on timeline entries. Decorative minute effects may skip phases or whole minutes.

A condition can use the reserved field `$hour` with integer bounds 0–23. The token `{{date.hour}}` displays the local hour. Split an overnight range into two conditions inside visibleAny. Hourly scenes follow the timeline, which iOS may defer.

Use `{"record": true}` as an action, alone or with other mutations. Each accepted tap updates that action's private journal, even if a field was already at its maximum. The three tokens for an action named feed are `{{elapsed.feed}}` for local calendar days since its latest entry (an em dash before the first), `{{streak.feed}}` for consecutive days ending today or yesterday and `{{week.feed}}` for taps today and the six preceding calendar days. Counts saturate at one million per day or consecutive days. Each of up to eight journals retains the last seven daily buckets plus the running streak. Crossing a local midnight counts as a day even across daylight saving changes. Recording after the device date moves back to a preceding day starts a new sequence. Timers and journals stay out of exported layouts.

Use `{"random": "card"}` to choose another index in a local field's inclusive range. Use `{"shuffle": ["left", "middle", "right"]}` to assign a fresh permutation of 0 through 2. A shuffle requires 2–12 distinct fields, each with a maximum equal to the list length minus one. The new permutation always differs from the preceding one. Define the initial fields as a permutation to start with each value visible once. Avoid decay on those fields to preserve uniqueness between taps. A field can only have one writer per action. Random choices are made locally when applying an action.

Set `recordAmount` to a state field name to add its current positive integer instead of one. For example, `{"record":true,"recordAmount":"qty","set":{"qty":0}}` records the selected quantity before clearing it. Zero disables the action. The day bucket still saturates at one million. Use `$week.feed` as a condition field or numeric state expression for the rolling total (0–7,000,000). A zero denominator yields a missing value, useful for stock forecasts before the first withdrawal.

## Weighed records

A weigh action snapshots one scalar reading from a numeric shortcut or HTTP source. Gross and tare use the same units. The sample must be from today, no later than the tap, strictly larger than the nonnegative tare and at most one million. The source and update timestamp identify the reading, so two taps cannot claim the same update. A new measurement needs a new source update. There is no direct scale pairing.

```json
{
  "actions": {
    "roma": {"weigh": {"source": "scale", "tare": 0.5}},
    "plum": {"weigh": {"source": "scale", "tare": 0.5}},
    "undo": {"undoWeigh": true}
  }
}
```

The journal holds up to 64 readings across all varieties for the day. Undo removes the latest entry and permits reassignment. The tokens `{{count.roma}}`, `{{net.roma}}` and `{{stack.roma}}` report today's quantity, total net weight to three decimals and a stack of up to eight blocks with an overflow indicator. Allow eight text lines for a full stack. Earlier days disappear from totals at local midnight and are purged on the next journal write. Undo only applies to the weight history. Use a standalone undo action to avoid unrelated state changes.

## Monthly records

Use a numeric series with labels of the form `YYYY-MM-DD|stamp|title`. Use a compact stamp such as G for gym or R for rock. The current local Gregorian month determines the display. The date, stamp and title share the series label limit of 48 UTF-8 bytes.

```csv
entry,grade
2028-02-29|G|Gym traverse,5
2028-02-29|R|Crag traverse,7
```

Connect the CSV to a source named `log` with `csv` set to `{"labelKey":"entry","valueKey":"grade","limit":48}`. A day button uses an action such as `{"selectDay":{"source":"log","day":29}}` and label `{{stamp.log.29}}`. The day number displays up to two distinct stamps. Invalid dates for that month are blank and disabled. A tap changes the detail token `{{entry.log}}` to the ISO date and matching titles. It defaults to today. `{{month.log}}` displays the month, and `{{best.log}}` displays the day and title of the highest numeric record. Labels outside this month and malformed rows do not contribute. The grid in case 038 is sequential from day one, independent of weekday.

## Fixture inputs

- 003 takes three numeric probe percentages keyed by stable bed IDs. Missing readings leave rows in their original positions. A binding sorts them after all readings arrive.
- 037 reads four distinct routes with `route,area` headers. Area codes 1 and 2 correspond to West and East. The atlas is a diagram.
- 089 uses four short lines per genre with `id,before,after` headers and numeric IDs. Import each genre file into both corresponding sources, once for each side of the particle. Keep row order stable because marks use positions. Example row: `1,今日,晴れです`.

## Shortlisting and Reminders

Case 028 uses `"suggestions": {"source":"book","excluding":["blue","red"]}`. Each source is a labeled numeric CSV. Connect both menus and the recipe book in Sources. A menu has `dish,id` headers, for example `Soup,1`. Its identifier and title both suppress matching recipes. The catalog uses the same headers and stable numeric IDs. Each label contains the title and semicolon-separated items after a vertical bar.

```csv
dish,id
Soup|Tomatoes;Stock,1
Rice|Rice;Onions,2
Rice|Lemon,2
Salad|Cucumber;Olives,3
Pasta|Penne;Basil,4
Stew|Potatoes;Carrots,5
```

Use repeated rows with the same ID and title for longer lists. Each label must fit 48 UTF-8 bytes. The engine considers up to 48 rows in file order and accepts 1–12 nonempty items per suggestion. It skips malformed groups and duplicate titles. It waits for all exclusion lists (1–4) before displaying choices. The tokens `{{menu.blue}}` and `{{menu.red}}` show the menu labels. `{{choice.0}}` through `{{choice.2}}` show distinct available suggestions. Missing choices display a dash.

Use a button or link with destination `remind-0`, `remind-1` or `remind-2` to review the current suggestion in the host app. Review the titles, choose a writable list and confirm the addition. Select an existing shared list if the household should see the reminders. Sharing and synchronization are managed by Reminders. The app asks for full Reminders access when choosing a list. A layout cannot choose a list or write automatically. No list identifier is exported. If the selection changes during review, reopen before adding. Existing reminder titles are not deduplicated.
