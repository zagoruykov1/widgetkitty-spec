# Interactive boards

A board uses one native set of rules. The document selects the rules and dimensions. No game code or move history travels with a layout.

```json
{"type":"board","board":{"kind":"mines","columns":6,"rows":4,"mines":5}}
```

Place one board per family outside buttons and repeated rows. If several families contain boards they must share the same board specification. Use the layout's foreground, background, secondary and accent colors to theme the controls. Reserve the full available space.

- [Fifteen](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/fifteen.json) requires 0.15 and `"supportedFamilies":["large"]`. Use `{"type":"board","board":{"kind":"fifteen","columns":4,"rows":4}}` as the layout. Tap a highlighted tile next to the gap to slide it one square. Arrange 1–15 in row order with the gap at the bottom right. The counter tracks legal moves. Shuffle starts a solvable game and clears the counter. The foreground colors the tiles, secondary colors their numbers and accent marks legal moves. Use contrasting colors. No external actions or timer are needed.
- [Mines](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/064.json) fits Medium. Choose 3–8 columns, 3–6 rows, at most 32 cells and at least one mine and one safe cell. Tap the flag to switch modes. A covered tile toggles its flag in flag mode. In reveal mode the first reveal is safe and empty areas open together. Reveal all safe tiles to win.
- [Maze](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/066.json) works best in Large. Each dimension is odd, from 7 to 13. Move one step at a time with the arrows. Find the key and then visit the chest. Each new maze has connected corridors.
- [Pixels](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/070.json) works best in Large. Each dimension is even, from 4 to 12. Supply eight distinct six-digit hex colors in `palette`. Select an area to edit at double scale. Tap a swatch or the eraser and tap cells. Return to the overview with the grid button. At most 36 cells receive input in one area.

Each saved layout owns its board. The preview and Home Screen buttons apply the same commands to the shared local store. Theme changes preserve progress. Changing the board specification resets it. Duplicates start fresh. The restart button generates a new field or maze. Drawings persist until erased or the layout is removed.

WidgetKit controls refresh timing. Wait for one move to appear before sending the next. Small controls and the number of buttons need testing on the target device. The native tests cover game rules and persistence independently of WidgetKit delivery.
