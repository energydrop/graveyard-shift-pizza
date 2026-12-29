import SwiftUI
import WebKit

/// Shows the game. The game is one page inside the app, so nothing is ever loaded from the internet.
struct GameView: UIViewControllerRepresentable {
    let game: GameBridge

    func makeUIViewController(context: Context) -> GameViewController { GameViewController(game: game) }
    func updateUIViewController(_ controller: GameViewController, context: Context) {}
}

final class GameViewController: UIViewController {
    private let game: GameBridge

    init(game: GameBridge) {
        self.game = game
        super.init(nibName: nil, bundle: nil)
    }

    required init?(coder: NSCoder) { fatalError("init(coder:) is not used") }

    override var prefersStatusBarHidden: Bool { true }
    override var prefersHomeIndicatorAutoHidden: Bool { false }
    // The first swipe from an edge belongs to the game, the second one to the phone.
    override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { [.bottom, .left, .right] }

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = UIColor(red: 0.047, green: 0.031, blue: 0.027, alpha: 1)
        let web = game.makeWebView()
        web.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(web)
        NSLayoutConstraint.activate([
            web.topAnchor.constraint(equalTo: view.topAnchor),
            web.bottomAnchor.constraint(equalTo: view.bottomAnchor),
            web.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            web.trailingAnchor.constraint(equalTo: view.trailingAnchor)
        ])
        game.start()
    }
}
