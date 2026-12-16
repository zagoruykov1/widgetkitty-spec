# WidgetKitty JSON v1

Create an interactive iPhone Home Screen widget in a conversation with your preferred AI agent. You need WidgetKitty 0.11 or later on iPhone to import it. No skill installation, developer account or local build is required to author a widget.

## Start here

1. Copy the [English prompt](prompt.en.txt) or [Russian prompt](prompt.ru.txt) into your agent. The gallery's **Create your own** button copies the same prompt.
2. Describe the result you want. For example, “Track cups of water with a ring and a button. Reset each morning. Let me customize the heading.”
3. Answer the agent's questions. If your chat cannot read links, paste the [self-contained reference](AGENT.md) into the conversation or copy the prompt with the reference from the gallery.
4. Copy just the JSON into WidgetKitty → + → Paste. Review it and tap Add to My Widgets. Connect data sources only if you trust them.
5. Add WidgetKitty to the Home Screen, choose a size, then use Edit Widget → Layout to select your saved widget.

Keep your JSON. To change it, send the original document and your request back to the agent. Importing the same ID creates a copy. In the web gallery choose Open editor → JSON and paste the document. Use Visual to drag layers and change styles. Download the result before closing the tab. See [agent controls](editor-guide.md).

## Reference

- [Conversation and source handoff](SKILL.md) and [single-file agent reference](AGENT.md)
- [Format and limits](docs/widget-spec.md) and [JSON Schema](Schemas/widget.schema.json)
- [Year progress](Examples/year-progress.json), [interactive habits](Examples/daily-habits.json), [vector artwork](Examples/orbit.json) and [weather](Examples/tyumen.json)
- [All examples](Examples) and [advanced use cases](Examples/advanced)
- [Optional local validation, packaging and QR transfer](DEBUG.md)

A document describes native components and bounded actions. Keep credentials and personal information out of source. iOS controls widget refresh timing. The app validates imports and asks before connecting data sources.
