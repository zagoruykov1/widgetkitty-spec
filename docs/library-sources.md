# Device libraries

Declare at most one library per layout. Give the source a short label, a library kind and the text value type. A library node refers to that source by ID. The node accepts the standard style and visibility modifiers. Use stacks, conditional styles, positioning, palette and family layouts around it.

```json
{
  "schemaVersion": 1,
  "id": "weekly-events",
  "name": "This week",
  "supportedFamilies": ["small", "medium"],
  "sources": {
    "events": {
      "type": "library",
      "valueType": "text",
      "label": "Choose a calendar",
      "library": "eventWeek"
    }
  },
  "layout": { "type": "library", "value": "events" }
}
```

Open the saved layout and choose **Connections**. Select the collection on this device. The layout cannot specify a calendar, path, album, portrait, location or recipient. Copies and imports start disconnected. The App Group holds the selection, bookmark if applicable, and bounded display data in the layout state. Export omits them. Disconnect deletes the grant and cached items. WidgetKit may retain the prior presentation until it redraws.

| Library | Setup and behavior |
| --- | --- |
| [eventCountdown](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/014.json) | Select a calendar. Optionally enter a case-insensitive title fragment first, for example Soundcheck. A system countdown targets the nearest upcoming match within 365 days. |
| [eventWeek](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/075.json) | Select a calendar and optional title fragment. Seven columns follow the current calendar week. Up to 42 events are cached, up to three visible per day. Tap an event for read-only EventKit details. |
| [dailyPhoto](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/039.json) | Pick an accessible album. WidgetKitty chooses a random image on the first refresh of the local day. Tap the dated preview to view that asset at up to 2048 pixels. Photos downloads stay disabled. Download cloud-only assets in Photos first. |
| [recentAudio](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/017.json) | Pick a folder with local AIF, AIFF, CAF, M4A, MP3 or WAV recordings. Three most recently modified files show 40 amplitude samples each. Tap to play in WidgetKitty. |
| [latestPDF](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/019.json) | Choose a folder. The first page of the most recently modified PDF appears with its modification date. Tap for Quick Look. |
| [routeMap](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/015.json) | Allow Calendar and foreground Location. The next matching timed event with an address in 30 days supplies the destination. Prefer a pinned location. Text searches must resolve to one result. A light driving route, expected drive duration and leave-by time link to Apple Maps. |
| [routeClock](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/021.json) | Same setup. The timer counts down to departure. The bus steps around the dial on timeline entries during the final hour, nominally every five minutes. |
| [availability](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/027.json) | Choose a group schedule, two distinct work calendars and two portraits. Use one timed event per group. Up to three upcoming intervals in seven days show work conflicts. Free and cancelled work events do not block availability. Tap a row and choose confirmation or swap to share a message. The user chooses a recipient and sends explicitly. No shared assignment database or delivery acknowledgment. |

Folder scans cover the first level only. Use at most 2,048 visible entries and files up to 32 MiB. Symlinks are excluded. Stale bookmarks require reconnection. Open WidgetKitty or tap Refresh to rescan. Photo and calendar snapshots can also refresh when WidgetKit requests another timeline. The native timer updates between entries. WidgetKit controls timeline delivery.

Route sources send a location and destination to Apple Maps for an estimate while WidgetKitty is open. Refresh before relying on a travel time. Traffic and origin are sampled on app activation or manual refresh. The driving estimate uses [MKDirections.ETAResponse.expectedTravelTime](https://developer.apple.com/documentation/mapkit/mkdirections/etaresponse/expectedtraveltime) with the event arrival time. The [route duration](https://developer.apple.com/documentation/mapkit/mkroute/expectedtraveltime) assumes ideal conditions. No background location tracking is requested.

## Verification

Run the persona tests and evaluator. The tests cover parser and transfer compatibility, grant isolation, route invalidation, departure arithmetic and timeline spacing. Verify each system integration on iPhone with a consenting user and actual data. Confirm revoked permissions, deleted or moved files, blocked cloud-only assets, disabled location, recurring events and a changed calendar. Check actual widget links, playback, details and share sheets separately from host previews.

Apple references include [directory grants](https://developer.apple.com/documentation/uikit/providing-access-to-directories), [EventKit permissions](https://developer.apple.com/documentation/eventkit/accessing-the-event-store) and [Photos access](https://developer.apple.com/documentation/photokit/requesting-authorization-to-access-photos).
