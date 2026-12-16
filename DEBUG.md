# Optional validation and debugging

To create a widget, paste the [authoring instructions](SKILL.md) into a chat or use the gallery prompt. No setup is required for that workflow.

For local diagnostics, use a checkout or extracted archive and run from the directory containing this file. The optional CLI uses Python 3.11+, jsonschema and segno. uv resolves the declared dependencies on first use. Review scripts before running them. Use new paths for outputs.

```sh
uv run --no-project --script scripts/widget.py --portable init my-widget my-widget.json --example daily-habits
uv run --no-project --script scripts/widget.py --portable validate my-widget.json
uv run --no-project --script scripts/widget.py --portable pack my-widget.json my-widget.widgetkitty
uv run --no-project --script scripts/widget.py --portable unpack my-widget.widgetkitty editable
uv run --no-project --script scripts/widget.py --portable qr my-widget.widgetkitty codes
```

Portable checks cover the schema and selected resource and reference limits including timer declarations, readings and HTTP refresh targets. Import into the iPhone app to check the native parser, rendering and actions. An unpacked folder contains widget.json without images and assets/ with named PNG and SVG files. Packing resolves asset names. Repacking can change formatting. Keep the original JSON for edits.

For file transfer, use Import Widget File. To transfer via QR, scan each numbered page in one session. Review data connections before enabling them.

The separate full development archive includes native Mac sources. Only with those sources, Swift 6 and Xcode, omit --portable to include native validation. The preview command accepts INPUT OUTPUT.png --size medium --dark. It renders initial state without personal connections. Only on explicit request, push INPUT opens AirDrop for the user to pick a recipient. A transfer does not establish installation. The public specification repository does not ship native sources.
