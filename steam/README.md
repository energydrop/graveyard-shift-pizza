# The Steam version

A Windows, Mac and Linux program with the game inside it. It works without an internet connection, keeps the save as a normal file, supports controllers, and gives out Steam achievements.

## Try it

Install [Node.js](https://nodejs.org) 22 or newer, then:

```
cd steam
npm install
npm start
```

`npm test` opens the game, checks that it starts, saves and loads, and closes it again.

## Build it

Build each version on its own kind of computer. The result is a folder in `steam/dist`.

| Version | Command | Folder |
| --- | --- | --- |
| Windows | `npm run build:win` | `dist/win-unpacked` |
| Mac | `npm run build:mac` | `dist/mac*` |
| Linux and Steam Deck | `npm run build:linux` | `dist/linux-unpacked` |

If you don't have all three computers, GitHub can do it: open the Actions page of this repository, pick **Store builds** and download the finished folders.

The Mac version has to be signed and notarized with an Apple Developer account before Steam will accept it. Windows signing is optional.

## Put it on Steam

1. Sign up at [Steamworks](https://partner.steamgames.com/steamdirect) with your own name and bank details, and pay the $100 fee for the game.
2. Steam gives the game a number, called an App ID. Put it in `steam/steam.json` in place of `0`, and build again.
3. Fill in the store page. The words are in `store/store_page.md` and the pictures and the trailer are in `store/launch/`.
4. Under **Installation > General**, set the launch options: `Graveyard Shift Pizza.exe`, `Graveyard Shift Pizza.app` and `graveyard-shift-pizza`.
5. Upload the three folders with [SteamPipe](https://partner.steamgames.com/doc/sdk/uploading).
6. Add the achievements and the cloud saves below, then press **Publish**.
7. Fill in the content survey. The answers are in `store/store_page.md`.
8. Send the store page and the build for review.

Things that take time: Valve reviews the store page and the build (plan on a week for each), the page has to be up as "Coming soon" for at least two weeks, and there is a waiting period after you pay the fee. Valve's own pages say 21 days in one place and 30 in another, so pay early.

## Achievements

Add these under **Stats & Achievements**. The API name has to match exactly.

| API name | Name | Description |
| --- | --- | --- |
| `NIGHT1` | Clocked out | Finish your first night. |
| `PERFECT` | Nothing to complain about | Get seven out of seven right in one night. |
| `HALF` | Five weeks | Finish chapter five. |
| `RENT` | Paid in full | Pay the landlord. |
| `CAUGHT` | Shoes on the mat | Get carried home. |
| `SHOW` | Don't touch that dial | Watch the television until it watches back. |
| `CAT` | There is a cat | Hear what she has to say. |
| `LAP` | Doomscrolling | Read ten nights of Gravebook. |
| `CREW` | Eight | Learn everybody's name. (hidden) |
| `LINE` | Party line | Talk to all nine of them on the phone. (hidden) |
| `END_MONDAY` | Monday | See the first ending. (hidden) |
| `END_DAYS` | Days | See the second ending. (hidden) |
| `END_OPEN` | Open | See the third ending. (hidden) |
| `ENDS` | Any day of the week | See all three endings. (hidden) |

The icons are in `store/launch/achievements`: `NIGHT1.png` is the color one and `NIGHT1_gray.png` is the gray one, and so on.

## Cloud saves

Turn on **Steam Auto-Cloud** and add these three files for each system: `save.json`, `customer.json`, `settings.json`.

| System | Root | Folder |
| --- | --- | --- |
| Windows | WinAppDataRoaming | `GraveyardShiftPizza/saves` |
| Mac | MacAppSupport | `GraveyardShiftPizza/saves` |
| Linux | LinuxHome | `.config/GraveyardShiftPizza/saves` |
