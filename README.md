# Graveyard shift pizza

A third-person 3D horror pizza shop game that runs in the browser. You play Jessica, the new night hire at a very old pizzeria. Her shift runs from 11 PM to 7 AM, ten customers a night.

## How to play

Open `index.html` in a browser. No build step or server is needed. It is designed for computers and tablets, and also runs on phones.

- **Moving around:** W A S D or the arrow keys walk, Shift hurries, dragging looks round and scrolling zooms, or click where Jessica should go. On a touch screen the left side steers, the right side looks, two fingers zoom and a tap walks there.
- **Before work:** get Jessica ready in her apartment, then walk her downstairs to the car.
- **Start of shift:** clock in on the machine in the kitchen. The code is 1 1 1 1.
- **Take the order:** choose what Jessica says, listen to the order, then answer Yes! or What? You can ask What? twice.
- **Make the pizza:** pick a pan and hold the button down on the dough until it says ENOUGH. Bake it, cut it if they asked, and box it. An order can have up to two pizzas.
- **Pour the drinks:** take a cup, set it under the spout, hold the button, put the lid on and place it in the carrier. An order can have up to four.
- **Serve:** look for the exclamation point. Walk the order over to customers at a table. Click or tap customers waiting at the counter.
- **Answer the phone** when it rings.
- **Close up:** wipe, sweep, mop, take out the trash and restock before you clock out.
- **After work:** drive home, eat, brush her teeth, and click the bed to sleep.

Tips fill the jar on the counter. Money earned each night pays for upgrades. The story runs ten chapters of five nights each.

## Files

- `index.html`: the whole game (markup, styles and script in one file).

The 3D rooms use three.js r128, loaded from cdnjs, so the first load needs an internet connection. Without it, or without WebGL, the game falls back to a simpler flat version. Detail is lowered automatically on slower devices. Sound is generated in the browser.

Progress is saved in the browser's local storage.
