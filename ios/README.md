# The iPhone and iPad version

A small app with the game inside it. It works without an internet connection, keeps the save as a file on the phone, pauses when you leave it, and supports game controllers. There is nothing to install besides Xcode.

## Try it

You need a Mac with Xcode 26 or newer.

1. Open `ios/GraveyardShift.xcodeproj`.
2. Pick an iPhone or iPad at the top and press the play button.
3. For a real phone, choose your team under **Signing & Capabilities** first.

If you change `index.html`, make the app's copy again: `cd tools && npm install && npm run bundle`.

## Put it on the App Store

1. Join the [Apple Developer Program](https://developer.apple.com/programs/) with your own Apple Account. It is a yearly fee.
2. In Xcode, choose your team. If `com.graveyardshiftpizza.game` is taken, change it to something of yours.
3. In [App Store Connect](https://appstoreconnect.apple.com), add a new app with the same bundle ID.
4. In Xcode, pick **Any iOS Device**, then **Product > Archive**, then **Distribute App**.
5. Try it with TestFlight on a real iPhone and a real iPad before anything else. Nobody has done that yet.
6. Fill in the page. The words and answers are in `store/app_store_page.md`, and the pictures are in `store/screenshots/`.
7. Put `PRIVACY.md` on a web page. Apple asks for a link to it. The one on GitHub works.
8. Press **Submit for Review**.

## What Apple may ask about

Apple turns down apps that are only a website in a wrapper. This one is a complete game that is stored inside the app, works offline and never opens a web page, so say that in the review notes. The wording is in `store/app_store_page.md`.
