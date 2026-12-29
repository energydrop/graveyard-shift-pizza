import AVFoundation
import UIKit
import WebKit

/// Everything the page can ask the phone for: keeping the save, and a buzz when something jumps out.
final class GameBridge: NSObject, ObservableObject {
    static let scheme = "graveyard"
    private let home = URL(string: "graveyard://game/index.html")!
    private let store = SaveStore()
    private let thump = UIImpactFeedbackGenerator(style: .heavy)
    private weak var web: WKWebView?

    func makeWebView() -> WKWebView {
        let config = WKWebViewConfiguration()
        config.setURLSchemeHandler(PageHandler(), forURLScheme: Self.scheme)
        config.mediaTypesRequiringUserActionForPlayback = []
        config.allowsInlineMediaPlayback = true
        config.websiteDataStore = .default()
        config.userContentController.add(WeakHandler(self), name: "game")
        config.userContentController.addUserScript(WKUserScript(source: startScript(), injectionTime: .atDocumentStart, forMainFrameOnly: true))

        let view = WKWebView(frame: .zero, configuration: config)
        view.navigationDelegate = self
        view.isOpaque = false
        view.backgroundColor = .clear
        view.scrollView.isScrollEnabled = false
        view.scrollView.bounces = false
        view.scrollView.contentInsetAdjustmentBehavior = .never
        view.scrollView.pinchGestureRecognizer?.isEnabled = false
        view.allowsLinkPreview = false
        view.allowsBackForwardNavigationGestures = false
        #if DEBUG
        if #available(iOS 16.4, *) { view.isInspectable = true }
        #endif
        web = view
        return view
    }

    func start() {
        try? AVAudioSession.sharedInstance().setCategory(.ambient, mode: .default)
        web?.load(URLRequest(url: home))
    }

    /// Opens the page again. The start script is made again first, so it has the newest save.
    private func restart() {
        guard let web else { return }
        let content = web.configuration.userContentController
        content.removeAllUserScripts()
        content.addUserScript(WKUserScript(source: startScript(), injectionTime: .atDocumentStart, forMainFrameOnly: true))
        web.load(URLRequest(url: home))
    }

    func pause() { web?.evaluateJavaScript("try{ if(typeof AC!=='undefined'&&AC) AC.suspend(); if(typeof playing==='function'&&playing()&&!document.querySelector('.ov.on')&&!document.body.classList.contains('film')) openMenu() }catch(e){}") }
    func wake() { web?.evaluateJavaScript("try{ if(typeof AC!=='undefined'&&AC) AC.resume() }catch(e){}") }

    /// Runs before the game does: hands it the last save, and gives it a way to write the next one.
    private func startScript() -> String {
        let saved = Self.json(["s": store.read("save.json"), "c": store.read("customer.json")])
        let options = Self.json(store.read("settings.json"))
        return """
        window.NATIVE_SAVE = \(saved);
        window.NATIVE_OPT = \(options);
        window.NATIVE = (function(){ var send = function(k, a, b){ try{ webkit.messageHandlers.game.postMessage({k: k, a: a || '', b: b || ''}) }catch(e){} };
          return { platform: 'ios', save: function(s, c){ send('save', s, c) }, saveOpt: function(o){ send('options', o) }, rumble: function(){ send('buzz') }, reload: function(){ send('reload') } } })();
        document.addEventListener('gesturestart', function(e){ e.preventDefault() });
        document.addEventListener('contextmenu', function(e){ e.preventDefault() });
        """
    }

    private static func json(_ value: Any) -> String {
        guard let data = try? JSONSerialization.data(withJSONObject: value, options: [.fragmentsAllowed]),
              let text = String(data: data, encoding: .utf8) else { return "null" }
        // These two are allowed in JSON but would end a line of JavaScript in older engines.
        return text.replacingOccurrences(of: "\u{2028}", with: "\\u2028").replacingOccurrences(of: "\u{2029}", with: "\\u2029")
    }
}

extension GameBridge: WKScriptMessageHandler {
    func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
        guard let body = message.body as? [String: String], let kind = body["k"] else { return }
        switch kind {
        case "save":
            store.write("save.json", body["a"] ?? "")
            store.write("customer.json", body["b"] ?? "")
        case "options":
            store.write("settings.json", body["a"] ?? "")
        case "reload":
            restart()
        case "buzz":
            thump.impactOccurred(intensity: 1)
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.12) { [weak self] in self?.thump.impactOccurred(intensity: 0.8) }
        default:
            break
        }
    }
}

extension GameBridge: WKNavigationDelegate {
    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction, decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        // The game never leaves its own page.
        decisionHandler(action.request.url?.scheme == Self.scheme ? .allow : .cancel)
    }

    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        // iOS took the memory back. The game picks up at the last customer.
        restart()
    }
}

/// Keeps the page from holding on to the bridge forever.
private final class WeakHandler: NSObject, WKScriptMessageHandler {
    private weak var target: WKScriptMessageHandler?
    init(_ target: WKScriptMessageHandler) { self.target = target }
    func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) { target?.userContentController(controller, didReceive: message) }
}

/// Serves the page that is packed inside the app.
private final class PageHandler: NSObject, WKURLSchemeHandler {
    func webView(_ webView: WKWebView, start task: WKURLSchemeTask) {
        guard let asked = task.request.url, asked.path == "/index.html",
              let file = Bundle.main.url(forResource: "index", withExtension: "html"),
              let data = try? Data(contentsOf: file),
              let reply = HTTPURLResponse(url: asked, statusCode: 200, httpVersion: "HTTP/1.1", headerFields: ["Content-Type": "text/html; charset=utf-8", "Content-Length": String(data.count)])
        else { task.didFailWithError(URLError(.fileDoesNotExist)); return }
        task.didReceive(reply)
        task.didReceive(data)
        task.didFinish()
    }

    func webView(_ webView: WKWebView, stop task: WKURLSchemeTask) {}
}

/// The save is a small file on the phone. The one before it is kept as well, in case the phone dies halfway through.
struct SaveStore {
    private var folder: URL {
        let base = FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0].appendingPathComponent("saves", isDirectory: true)
        try? FileManager.default.createDirectory(at: base, withIntermediateDirectories: true)
        return base
    }

    func read(_ name: String) -> String {
        for file in [folder.appendingPathComponent(name), folder.appendingPathComponent(name + ".bak")] {
            if let data = try? Data(contentsOf: file), (try? JSONSerialization.jsonObject(with: data)) != nil, let text = String(data: data, encoding: .utf8) { return text }
        }
        return ""
    }

    func write(_ name: String, _ text: String) {
        let file = folder.appendingPathComponent(name)
        guard !text.isEmpty else { try? FileManager.default.removeItem(at: file); try? FileManager.default.removeItem(at: folder.appendingPathComponent(name + ".bak")); return }
        guard text.utf8.count < 4_000_000, let data = text.data(using: .utf8), (try? JSONSerialization.jsonObject(with: data)) != nil else { return }
        if let old = try? Data(contentsOf: file) { try? old.write(to: folder.appendingPathComponent(name + ".bak"), options: .atomic) }
        try? data.write(to: file, options: .atomic)
    }
}
