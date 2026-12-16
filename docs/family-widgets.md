# Family widgets

## Color hunt

Use [the small layout](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/024.json) and connect its `colorHunt` library source to a photo album. The reader samples a random square from one random, locally available photo per day. Its side measures about a tenth of the shorter dimension. The widget caches a color, date and local asset identifier. It does not cache a photo thumbnail for this source.

Tap the swatch and choose **Compare color** to give camera access and photograph an object. The app samples the central square. The score is 100 times one minus the root mean squared difference between the two normalized sRGB triples, rounded to the nearest integer. Light and white balance affect the score. It is a game, not a calibrated measurement. The app does not save captures.

## Family calls

Use [the large layout](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/057.json). Each plain destination button has its own name and key. In the layout settings, open each destination, choose Phone, enter its number, optionally choose a portrait, and save. Large buttons leave room above the label for the image. Custom child views replace that default appearance.

The app keeps the number and a resized JPEG on device. It strips embedded photo metadata and limits portraits to 18,000 bytes apiece. Sharing includes the names in the document. Numbers and portraits stay out of the document. Disconnecting a destination deletes both. Tap a button and confirm the displayed number before dialing.

## Ready together

Connect [the Medium layout](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Examples/advanced/022.json) to the current temperature in Tyumen from [Open-Meteo](https://open-meteo.com/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adjust the coordinates in the request for a different city. Tap each animal three times to dress it and bring it to the door. The layout chooses different clothing below 15 °C using the last supplied temperature. Each child's progress resets daily.
