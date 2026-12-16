# Data and actions in 0.12

## Refresh on tap

Declare {"refresh":{"source":"stars"}} as the entire rule and assign its ID to a button. It only accepts a declared HTTP source. A tap uses the current connection and bypasses the periodic interval. Concurrent requests share the existing reservation. A revoked grant cannot commit a response. Failure retains the last valid sample and records diagnostics. Browser previews simulate an update without contacting the endpoint. See [Swift Stars](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/swift-stars.json).

## Local destinations

Give a link or button a symbolic destination such as `orders`. Use a visible label in value. A button can place a single layout tree under children. The widget opens WidgetKitty and shows the destination before leaving the app. In the layout settings the owner can save, change or disconnect a public HTTPS page, a phone number with an optional leading +, or the name of a Shortcut. The app builds the URL. No external URL, contact portrait, name of a Shortcut or phone grant is exported. Configure every imported copy separately.

Use `input-note` for direct entry into a declared shortcut source named note. Save validates the value and enables the source if necessary. Disconnect it in Connections. Use `result-game` for a Lichess or Wikipedia feed named game. This opens a confirmation for the page paired with its cached result. The phone needs an active placement to test links. Mac previews never run them.

## CSV

A shortcut source with valueType number can declare a csv object. Connect it first, then import from Files or pass UTF-8 text to Update Widget Data. Maximum input size is 32 KiB. Use a unique comma-separated header and 1–48 records within the declared limit. Quoted commas and doubled quotes work. Embedded newlines and invalid numbers fail the entire update. Include valueKey and optionally labelKey. Labels occupy 1–48 UTF-8 bytes each. Parsed series are limited to 6144 encoded bytes. Raw CSV stays out of exports.

```json
{"type":"shortcut","label":"Kiln","valueType":"number","csv":{"limit":48,"labelKey":"time","valueKey":"actual"}}
```

For [case 099](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/099.json) import the same file with headers time,plan,actual into both inputs. Use regular time steps. Charts place points by index. Set domain to a pair of increasing numbers for a fixed vertical range. Stack charts of equal length in a zstack for aligned plots. Set markers to true on a series chart to draw dashed vertical lines at nonzero samples. [Case 073](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/073.json) uses 25 aligned samples from the last six hours. Separate network requests can return different sample windows. Prefer a server that returns stable bucket boundaries.

Series accept order ascending or descending. Sort applies after limiting the input. `{{label.night.0}}` shows the first sorted label. Labels do not expand further tokens. Total persisted state is limited to 64 KiB, separate from documents and private portraits.

## Feed adapters

Connect each source explicitly. Default HTTPS JSON limits and credential restrictions still apply except for the following fixed formats.

| request.feed | Contract |
| --- | --- |
| [wikipedia](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/055.json) | English Wikipedia selected events. The app appends the local Gregorian month and day to the fixed base URL. Accept up to 1 MiB. Keep one short event and its associated article. |
| [lichess](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/056.json) | A public username and max=1. Read the latest standard game export as PGN. Show its last move, the piece via `{{piece.game}}` and a matching Lichess link. No live move stream. |
| [homeAssistant](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/079.json) | Use the [states REST endpoint](https://developers.home-assistant.io/docs/api/rest/) on a public HTTPS host with bearer enabled. Downloads all states up to 512 KiB. Only explicitly listed sensor, binary_sensor or light entities are cached. Use path $ and a numeric series with a sufficient limit. Map on/off to 1/0. For power, select devices measured in the same units. The token must be entered separately for each grant. |

[Case 016](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/016.json) expects a note containing two CSV blocks, separated by a blank line. Each block starts with song,flag. Use 0 for normal, 1 for encore and 2 for replacement. In Shortcuts find the note by name, get its body as text, split on the blank line and send each block to the corresponding enabled input with Update Widget Data. Map the note destination to a Shortcut that finds and shows the same note. The owner sets up and runs the automation. No general Notes permission is requested.

Open-Meteo examples use the [forecast API](https://open-meteo.com/en/docs) with [CC BY 4.0 attribution](https://open-meteo.com/en/licence). The ice cue uses local temperature and precipitation. It cannot determine actual road conditions. Never rely on cached widget data for safety decisions.
