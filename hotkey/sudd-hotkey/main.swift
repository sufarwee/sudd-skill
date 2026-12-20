// Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
// Menu-bar hotkey for sudd: copy Thai/non-English text, press ⌥⇧S, and your clipboard is
// replaced by the crisp English spec (pre-send token saving). The heavy lifting lives in
// sudd_clip.py; this app only registers the global hotkey (Carbon) and shows the menu item.
import AppKit
import Carbon

var hotKeyRef: EventHotKeyRef?
var handlerRef: EventHandlerRef?

func clipPath() -> String {
    if let env = ProcessInfo.processInfo.environment["SUDD_CLIP"],
       !env.isEmpty,
       FileManager.default.fileExists(atPath: env) {
        return env
    }
    let home = NSHomeDirectory()
    let candidates = [
        home + "/.claude/skills/sudd/scripts/sudd_clip.py",
        home + "/.config/opencode/skills/sudd/scripts/sudd_clip.py",
        home + "/.gemini/config/skills/sudd/scripts/sudd_clip.py",
    ]
    for c in candidates where FileManager.default.fileExists(atPath: c) {
        return c
    }
    if let res = Bundle.main.resourcePath {
        let bundled = res + "/sudd_clip.py"
        if FileManager.default.fileExists(atPath: bundled) { return bundled }
    }
    return ""
}

func runDistill() {
    let path = clipPath()
    guard !path.isEmpty else {
        notifyUser("sudd", "sudd_clip.py not found — run the installer or set SUDD_CLIP")
        return
    }
    DispatchQueue.global(qos: .userInitiated).async {
        let task = Foundation.Process()
        task.executableURL = URL(fileURLWithPath: "/usr/bin/env")
        task.arguments = ["python3", path]
        task.launch()
        task.waitUntilExit()
    }
}

func notifyUser(_ title: String, _ message: String) {
    let task = Foundation.Process()
    task.executableURL = URL(fileURLWithPath: "/usr/bin/osascript")
    task.arguments = ["-e", "display notification \"\(message)\" with title \"\(title)\""]
    task.launch()
}

func hotKeyHandler(_ nextHandler: EventHandlerCallRef?, _ event: EventRef?, _ userData: UnsafeMutableRawPointer?) -> OSStatus {
    runDistill()
    return noErr
}

final class AppDelegate: NSObject, NSApplicationDelegate {
    let statusItem = NSStatusBar.system.statusItem(withLength: NSStatusItem.variableLength)

    func applicationDidFinishLaunching(_ notification: Notification) {
        statusItem.button?.title = "⚡ sudd"
        let menu = NSMenu()
        let item = NSMenuItem(title: "Distill clipboard (⌥⇧S)", action: #selector(distill), keyEquivalent: "")
        item.target = self
        menu.addItem(item)
        menu.addItem(NSMenuItem.separator())
        let quit = NSMenuItem(title: "Quit", action: #selector(NSApplication.terminate(_:)), keyEquivalent: "q")
        menu.addItem(quit)
        statusItem.menu = menu
        registerHotKey()
    }

    @objc func distill() {
        runDistill()
    }

    func registerHotKey() {
        var eventType = EventTypeSpec(eventClass: OSType(kEventClassKeyboard), eventKind: UInt32(kEventHotKeyPressed))
        InstallEventHandler(GetApplicationEventTarget(), hotKeyHandler, 1, &eventType, nil, &handlerRef)
        let hotKeyID = EventHotKeyID(signature: OSType(0x53554444), id: 1) // 'SUDD'
        RegisterEventHotKey(
            UInt32(kVK_ANSI_S),
            UInt32(optionKey | shiftKey),
            hotKeyID,
            GetApplicationEventTarget(),
            0,
            &hotKeyRef,
        )
    }
}

let app = NSApplication.shared
let delegate = AppDelegate()
app.delegate = delegate
app.setActivationPolicy(.accessory)
app.run()