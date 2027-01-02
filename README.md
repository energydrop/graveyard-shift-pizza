# Graveyard shift pizza

A third-person 3D story horror game that runs in the browser. You play Jessica, the new night hire at a very old pizzeria. Her shift runs from 11 PM to 7 AM, seven customers a night. A lot of them have something to say.

## How to play

Open `index.html` in a browser. No build step or server is needed. It is designed for computers and tablets, and also runs on phones.

- **Moving around:** W A S D or the arrow keys walk, Shift hurries, dragging looks around and scrolling zooms. On a touch screen the left thumb walks, the right thumb looks and two fingers zoom.
- **The first night** starts at the shop. From the second night on you also see her at home before and after work.
- **Before work:** feed Miso the cat, brush Jessica's teeth and put on her uniform, then walk her downstairs to the car.
- **Her laptop:** walk up to it and click it to read Gravebook, before or after work. There is a new post every night, and an exclamation point over it when there is something to read.
- **Miso:** walk up to him to pet him or talk to him (1 and 2 on the keyboard). It calms Jessica down.
- **Her neighbors:** outside, walk up to a door and press "Knock on 1A" (or Space, a tap, or A on a controller). You can ask for something, or just hear what they have to say. There is more to hear as the weeks go by, and you never have to.
- **Across the road:** the gas station and the donut shop are open all night. Use the crosswalk, walk in, buy something to eat and talk to whoever is there. Eating calms her down. The motel office is open too. Look through the windows of the other stores on the street.
- **Her television:** walk up to it and press "Sit down and watch TV" (or Space) whenever you like. There are six channels, all with sound: change them with the arrow buttons or the arrow keys. Press "Get up" when you have seen enough.
- **Start of shift:** clock in on the machine in the kitchen. The code is 1 1 1 1.
- **Talking:** pick what Jessica says with a click, a tap or the number keys. People remember it.
- **Take the order:** listen to the order, then answer Sure or What? You can ask What? twice.
- **Make the pizza:** pick a pan and hold down on the dough until it says ENOUGH. Grab the wooden board, drag it right to the oven and let go. Changed your mind? Let go before the oven, or drag it back to the left, and it goes back on the table. If they want it well done, press "Bake it longer" when the bell rings: the bar at the side shows how baked it is and what they asked for. Then drag it to the cutting board, then into the box, and pull the lid down. It is cut into eight by itself. If the customer wants a different number, roll the cutter across it. For well done, turn the oven dial to bake it again. For raw, drag it past the oven into the box. An order can have up to two pizzas.
- **Pour the drinks:** drag a cup under a spout, hold PUSH, drag a lid onto it, then drag the cup into the carrier. An order can have up to four.
- **Serve:** look for the exclamation point. Walk the order over to customers at a table. Click or tap customers waiting at the counter.
- **Answer the phone** when it rings. You can talk back.
- **Read the news:** click or tap the TV in the dining room.
- **Items:** press I (or tap Items) to see everything Jessica has collected at work. Left click an item to look at it, and press I or Escape to close.
- **Dread:** scary things raise it, and it is slow to go away. The higher it is, the more her hands shake.
- **Close up:** wipe, sweep, mop, take out the trash and restock before you clock out. Some nights are messier than others.
- **At the dumpster:** some nights Jessica is not alone back there. Stay out of the red light, use the crates for cover and do not run. If she is caught, you try that part again.
- **After work:** drive home, give Miso his wet food, eat, wash Miso's dishes, shower, put on her pajamas, then walk to the bed and click it to sleep.
- **Prices:** a cheese pie starts at $12.99, toppings run $1.25 to $2.49, and drinks are $1.99 to $2.99. The pie goes up a dollar each time new toppings are added, and the chalkboard by the counter always shows the current menu.
- **Pay the rent:** save the money you make. She is behind, at $950 a month, and there is nothing to buy, so everything she earns goes toward it.

The story runs ten chapters of five nights each. There are three endings. What Jessica says to people over the ten weeks changes who is there at the end and what happens to them.

## Menu and settings

Press Escape (or tap Menu) to pause. You can change the volume, text size, brightness, picture quality and look speed, make lines wait until you press something, turn down the flashing and shaking, and have fewer jump scares or none.

## Controllers

Plug in an Xbox or PlayStation style controller and press A. The left stick walks, the right stick looks, A uses things, Y opens Items and Start pauses. In the kitchen the left stick moves a pointer, and holding A grabs.

## Saving

The game saves after every customer. "Continue" goes back to the customer you were on, and so does "Try again with this customer" after a bad night. After an ending you can go back to the last choice and give a different answer.

## Files

- `index.html`: the whole game (markup, styles and script in one file).
- `steam/`: the Windows, Mac and Linux program for Steam, with its store page and pictures. Start with `steam/README.md`.
- `ios/`: the iPhone and iPad app, with its store page and pictures. Start with `ios/README.md`.
- `tools/`: makes the copy of the game that works without an internet connection, for both of those.
- `PRIVACY.md`: the privacy policy that the stores ask for.

The people, the cat, the furniture and the food were modeled in Blender, and the shapes are stored inside `index.html`. The 3D rooms use three.js r128, loaded from cdnjs, so the first load in a browser needs an internet connection. The Steam, iPhone and iPad versions don't need one. Without it, or without WebGL, the game falls back to a simpler flat version. Detail is lowered automatically on slower devices. Sound is generated in the browser.

Progress is saved in the browser's local storage.

## Content

Horror for older teens and adults: jump scares, loud sounds, flashing lights, and themes of death and grief.
