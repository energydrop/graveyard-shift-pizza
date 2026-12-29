import SwiftUI

@main
struct GraveyardShiftApp: App {
    @Environment(\.scenePhase) private var phase
    @StateObject private var game = GameBridge()

    var body: some Scene {
        WindowGroup {
            GameView(game: game)
                .ignoresSafeArea()
                .background(Color(red: 0.047, green: 0.031, blue: 0.027).ignoresSafeArea())
                .statusBarHidden(true)
                .persistentSystemOverlays(.hidden)
                .preferredColorScheme(.dark)
        }
        .onChange(of: phase) { newPhase in
            // The page pauses itself and stops its sound when the app is put away.
            UIApplication.shared.isIdleTimerDisabled = (newPhase == .active)
            if newPhase == .background { game.pause() }
            if newPhase == .active { game.wake() }
        }
    }
}
