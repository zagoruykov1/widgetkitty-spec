# WidgetKitty JSON v1

Create an interactive iPhone Home Screen widget in a conversation with your preferred AI agent. You need WidgetKitty 0.15 or later on iPhone to import it. No skill installation, developer account or local build is required to author a widget.

## Start here

1. Copy the [English prompt](prompt.en.txt) or [Russian prompt](prompt.ru.txt) into your agent. The gallery's **Create your own** button copies the same prompt.
2. Describe the result you want. For example, “Track cups of water with a ring and a button. Reset each morning. Let me customize the heading.”
3. Answer the agent's questions. If your chat cannot read links, paste the [self-contained reference](REFERENCE.md) into the conversation or copy the prompt with the reference from the gallery.
4. Copy just the JSON into WidgetKitty → + → Paste. Review it and tap Add to My Widgets. Connect data sources only if you trust them.
5. Add WidgetKitty to the Home Screen, choose a size, then use Edit Widget → Layout to select your saved widget.

Keep your JSON. To change it, send the original document and your request back to the agent. Importing the same ID creates a copy. In the web gallery choose Open editor (beta) → JSON and paste the document. Use Visual to drag layers and change styles. Download the result before closing the tab. See [agent controls](editor-guide.md).

## Actions and bindings

[Pomodoro](Examples/pomodoro.json) is the reference widget tested on iPhone 11 Pro with WidgetKitty 0.13. Its Small and Medium layouts share one timer, two buttons, an adjustable duration and seven colors. See [Frame Animation and Progress Mask](docs/recipes/motion.md) for the repeating bite and a full-session sweep. WidgetKit may skip frames.

Try [Fifteen](Examples/fifteen.json) for a Large-only sliding puzzle with persistent moves on iPhone.

For a kitchen timer with a stepping scale, see [Rest dial](Examples/advanced/032.json) and [the tick preset](docs/recipes/motion.md#tick-014).

Try [Swift Stars](Examples/swift-stars.json) for a connected read. In the web editor select a button, open Actions and choose or create a rule. Select a visual layer and open Bindings to connect a property to a timer, state or connected reading. Use Try it to test the result. See the [catalog](docs/actions.md), [timer recipe](docs/recipes/timer.md) and [checklist](docs/checklist.md).

## Reference

- [Conversation and source handoff](SKILL.md) and [agent navigation](AGENT.md), [capabilities](Schemas/capabilities.json) and [full offline guide](REFERENCE.md)
- [Format and limits](docs/widget-spec.md) and [JSON Schema](Schemas/widget.schema.json)
- [Year progress](Examples/year-progress.json), [interactive habits](Examples/daily-habits.json), [vector artwork](Examples/orbit.json) and [weather](Examples/tyumen.json)
- [All examples](Examples) and [advanced use cases](Examples/advanced)
- [Optional local validation, packaging and QR transfer](DEBUG.md)

A document describes native components and bounded actions. Keep credentials and personal information out of source. iOS controls widget refresh timing. The app validates imports and asks before connecting data sources.
