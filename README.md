# Graveyard shift pizza

A horror pizza shop game that runs in the browser. You play Jessica, the new night hire at a very old pizzeria.

## How to play

Open `index.html` in a browser. No build step or server is needed. It works with a mouse or with touch, on a computer, tablet or phone.

- **Out front:** customers walk into a 3D dining room. When one reaches the counter you see them through Jessica's eyes. Listen to the order, then answer Yes! or What? They pay at the register (cash, card or old coins) before she goes to the kitchen.
- **In the kitchen:** spread sauce and cheese, place 12 pieces of each topping, drag the pizza to the oven, cut it on the cutting board if they asked for a certain number of slices, then drag it to a box.
- **Hand it over:** carry the box back out and drag it to the customer. A perfect pizza earns a tip in the jar on the counter. Mistakes are refunded out of the till.
- **Close up:** at the end of the shift, wipe the tables, sweep, mop, collect the trash and take it to the dumpster in the back lot. Sometimes someone is waiting out there.
- **Follow the notes:** the day manager leaves notes about how the night went. Not everyone who comes in is a customer.

Money earned each night pays for upgrades. Dread rises when strange things happen and makes Jessica's hands shake; if it fills the bar she faints and loses most of the night. Finishing night 5 opens the next chapter, with new toppings, new customers, ghosts and, in chapter 3, night-vision glasses.

## Files

- `index.html`: the whole game (markup, styles and script in one file).

The 3D dining room uses three.js r128, loaded from cdnjs, so the first load needs an internet connection. Without it, or without WebGL, the game falls back to a flat 2D dining room.

Progress is saved in the browser's local storage.
