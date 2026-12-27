# Graveyard shift pizza

A horror pizza shop game that runs in the browser. You play Jessica, the new night hire at a very old pizzeria.

## How to play

Open `index.html` in a browser. No build step or server is needed. It works with a mouse or with touch, on a computer, tablet or phone.

- **Out front:** customers walk into a 3D dining room. When one reaches the counter you see them through Jessica's eyes. Talk, listen to the order, then answer Yes! or What? You can ask What? twice; the third time they walk out. They pay at the register (cash, card or old coins) before she goes to the kitchen.
- **In the kitchen:** pick a tub and hold the button down on the dough. Sauce pours, cheese shakes down and toppings drop for as long as you hold. Too little or too much of anything upsets the customer, and each topping wants 12 pieces. Drag the pizza to the oven, cut it on the cutting board if they asked for a certain number of slices, then drag it to a box.
- **Hand it over:** carry the box back out and drag it to the customer. A perfect pizza earns a tip in the jar on the counter. Mistakes are refunded out of the till.
- **Close up:** wipe the tables, sweep and mop in short first-person scenes, collect the trash, stock the prep table from the walk-in freezer, and take the bags to the dumpster in the back lot. On delivery nights a truck is at the back door and something watches from the corner while you unload it.
- **Follow the notes:** the day manager leaves notes about how the night went. Not everyone who comes in is a customer.

Money earned each night pays for upgrades. Dread rises when strange things happen and makes Jessica's hands shake; if it fills the bar she faints and loses most of the night. Scares play as short cutscenes and restart the customer's timer.

The story runs ten chapters of five nights each. New toppings, customers, ghosts and night-vision glasses unlock along the way, each night is a little stranger than the last, and the ending loops back to the first night.

## Files

- `index.html`: the whole game (markup, styles and script in one file).

The 3D dining room uses three.js r128, loaded from cdnjs, so the first load needs an internet connection. Without it, or without WebGL, the game falls back to a flat 2D dining room. Sound is generated in the browser; the whispered name also uses the device's built-in speech voice where one exists.

Progress is saved in the browser's local storage.
