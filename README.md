# Graveyard shift pizza

A third-person 3D horror pizza shop game that runs in the browser. You play Jessica, the new night hire at a very old pizzeria. Her shift runs from 11 PM to 7 AM, ten customers a night.

## How to play

Open `index.html` in a browser. No build step or server is needed. It is designed for computers and tablets, and also runs on phones.

- **Moving around:** W A S D or the arrow keys walk, Shift hurries, dragging looks around and scrolling zooms. On a touch screen the left thumb walks, the right thumb looks and two fingers zoom.
- **Before work:** get Jessica ready in her apartment, then walk her downstairs to the car.
- **Start of shift:** clock in on the machine in the kitchen. The code is 1 1 1 1.
- **Take the order:** choose what Jessica says, listen to the order, then answer Yes! or What? You can ask What? twice.
- **Make the pizza:** pick a pan and hold down on the dough until it says ENOUGH. Drag the pizza to the oven, then to the cutting board, then into the box, and pull the lid down. It is cut into eight by itself. If the customer wants a different number, roll the cutter across it. For well done, turn the oven dial to bake it again. For raw, drag it past the oven into the box. An order can have up to two pizzas.
- **Pour the drinks:** drag a cup under a spout, hold PUSH, drag a lid onto it, then drag the cup into the carrier. An order can have up to four.
- **Serve:** look for the exclamation point. Walk the order over to customers at a table. Click or tap customers waiting at the counter.
- **Answer the phone** when it rings. It might be the day manager, and he does not like being ignored.
- **Read the news:** click or tap the TV in the dining room.
- **Items:** press I (or tap Items) to see everything Jessica has collected at work. Left click an item to look at it, and press I or Escape to close.
- **Dread:** scary things raise it, and it is slow to go away. The higher it is, the more her hands shake.
- **Close up:** wipe, sweep, mop, take out the trash and restock before you clock out.
- **After work:** drive home, eat, brush her teeth, then walk to the bed and click it to sleep.
- **Pay the rent:** save the money you make. She is behind.

Tips fill the jar on the counter. The story runs ten chapters of five nights each.

## Files

- `index.html`: the whole game (markup, styles and script in one file).

The 3D rooms use three.js r128, loaded from cdnjs, so the first load needs an internet connection. Without it, or without WebGL, the game falls back to a simpler flat version. Detail is lowered automatically on slower devices. Sound is generated in the browser.

Progress is saved in the browser's local storage.
