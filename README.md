# Graveyard shift pizza

A third-person 3D horror pizza shop game that runs in the browser. You play Jessica, the new night hire at a very old pizzeria. Her shift runs from 11 PM to 7 AM, ten customers a night.

## How to play

Open `index.html` in a browser. No build step or server is needed. It is designed for computers and tablets, and also runs on phones.

- **Moving around:** W A S D or the arrow keys walk, Shift hurries, dragging looks round and scrolling zooms, or click where Jessica should go. On a touch screen the left side steers, the right side looks, two fingers zoom and a tap walks. There is basic game controller support, not yet tested on real hardware.
- **Start of shift:** she drives into the lot, walks through to the kitchen and clocks in. The code is on the machine: 1 1 1 1. Then she ties on her apron.
- **Out front:** customers walk into the dining room. When one reaches the counter you see them through Jessica's eyes. Talk, listen to the order, then answer Yes! or What? You can ask What? twice; the third time they walk out. They pay at the register before she goes to the kitchen: they hand over cash or old coins and she puts it in the drawer, or they swipe their own card.
- **In the kitchen:** pick a tub and hold the button down on the dough. Sauce pours, cheese shakes down and toppings drop for as long as you hold. Two gauges beside the pizza show how much sauce and cheese is on; green means enough, red means too much. Too little or too much of anything upsets the customer, and each topping wants 12 pieces. Drag the pizza to the oven, cut it on the cutting board if they asked for a certain number of slices, then drag it to a box.
- **Hand it over:** carry the box back out, then tap the customer, drag the box to them, or walk it to their table. A perfect pizza earns a tip in the jar on the counter. Mistakes are refunded out of the till.
- **Answer the phone:** the telephone on the counter rings now and then while a customer is at the counter. Sometimes it is the day manager, who notices if you let it ring. Sometimes it is not.
- **Close up:** wipe the tables, sweep and mop in short first-person scenes, collect the trash, stock the prep table from the walk-in freezer, and take the bags to the dumpster in the back lot. The shop does not stay quiet while you clean. Some nights the tall man is standing in the freezer and you have to wait 15 seconds for him to leave. On delivery nights a truck is at the back door and something watches from the corner while you unload it. Out back he either hunts you or stands under the lamp, visible only when it flickers off. Then she hangs up her apron, you clock her out, and she drives home.
- **Follow the notes:** the day manager leaves notes about how the night went. Not everyone who comes in is a customer.

Money earned each night pays for upgrades. Dread rises when strange things happen and makes Jessica's hands shake; if it fills the bar she faints and loses most of the night. Scares happen around you without stopping the game, and restart the customer's timer. They are dealt from a shuffled deck, so they do not repeat until all of them have come up.

The story runs ten chapters of five nights each. New toppings, customers and ghosts unlock along the way, and each night is a little stranger than the last. Ghost customers sometimes show Jessica an old photograph, which plays a flashback to the shop's first year, and she sometimes finds a note left in the kitchen. From chapter 3 the shop changes at 3:00 AM: the walls sweat, and customers nobody can see leave handprints and footprints. The prologue, the flashbacks and the ending cannot be skipped, and the ending loops back to the first night.

## Files

- `index.html`: the whole game (markup, styles and script in one file).

The 3D rooms use three.js r128, loaded from cdnjs, so the first load needs an internet connection. Without it, or without WebGL, the game falls back to a flat 2D dining room. Detail is lowered automatically on slower devices. Sound is generated in the browser; the whispered name also uses the device's built-in speech voice where one exists.

Progress is saved in the browser's local storage.
