# -*- coding: utf-8 -*-
"""Build slide-data JSON for the Harness talk deck (Slider canonical template)."""
import json, html

# ─────────────────────────────── shared slide CSS ───────────────────────────────
SL = """<style>
.sl,.sl *{box-sizing:border-box;min-width:0}
.sl{font-family:"Avenir Next","Segoe UI",system-ui,sans-serif}
.nd{border:1px solid;border-radius:10px;padding:10px 14px;font-size:19px;font-weight:650;line-height:1.25;display:flex;flex-direction:column;gap:3px;justify-content:center}
.nd small{display:block;font-size:16px;font-weight:450;opacity:.82;line-height:1.35;letter-spacing:.01em}
.m{color:#8cc2ff;border-color:rgba(88,166,255,.50);background:rgba(88,166,255,.10)}
.r{color:#c2cbd8;border-color:rgba(173,183,196,.38);background:rgba(173,183,196,.07)}
.p{color:#f0c674;border-color:rgba(227,179,65,.50);background:rgba(227,179,65,.10)}
.g{color:#7ee787;border-color:rgba(63,185,80,.50);background:rgba(63,185,80,.10)}
.x{color:#ff9d97;border-color:rgba(248,81,73,.50);background:rgba(248,81,73,.10)}
.v{color:#d2b3ff;border-color:rgba(188,140,255,.50);background:rgba(188,140,255,.10)}
.ar{align-self:center;font-size:20px;color:#5f6b7a;flex:0 0 auto;line-height:1}
.pane{display:flex;flex-direction:column;min-height:0;border:1px solid #232c3b;border-radius:10px;overflow:hidden;background:#070a0f}
.pane-h{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:5px 12px;background:#111823;border-bottom:1px solid #232c3b;font-size:16px;color:#8b98a8;font-family:ui-monospace,Menlo,Consolas,monospace;white-space:nowrap;overflow:hidden}
.pane-h>span:first-child{overflow:hidden;text-overflow:ellipsis;min-width:0;flex:1 1 auto}
.bdg{font-size:14px;letter-spacing:.05em;text-transform:uppercase;color:#7ee787;border:1px solid rgba(63,185,80,.42);border-radius:999px;padding:1px 9px;white-space:nowrap;flex:0 0 auto}
.bdg.sim{color:#f0c674;border-color:rgba(227,179,65,.42)}
.code{margin:0;padding:10px 14px;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:17px;line-height:1.45;color:#c9d4e2;white-space:pre;overflow:hidden;flex:1;min-height:0}
.k{color:#ff7b72}.fn{color:#d2a8ff}.st{color:#a5d6ff}.cm{color:#6b7b90}.nm{color:#79c0ff}
.ha{background:rgba(227,179,65,.20);border-radius:3px;padding:0 3px;color:#ffd479;font-weight:600}
.hg{background:rgba(63,185,80,.18);border-radius:3px;padding:0 3px;color:#8ff0a0;font-weight:600}
.hb{background:rgba(88,166,255,.20);border-radius:3px;padding:0 3px;color:#a5d0ff;font-weight:600}
.hv{background:rgba(188,140,255,.20);border-radius:3px;padding:0 3px;color:#d2b3ff;font-weight:600}
.hx{background:rgba(248,81,73,.20);border-radius:3px;padding:0 3px;color:#ff9d97;font-weight:600}
.kk{font-size:16px;letter-spacing:.10em;text-transform:uppercase;color:#7d8998;font-weight:700}
.q{font-size:19px;line-height:1.5;color:#c3cddb}
.card{border:1px solid #232c3b;border-radius:10px;padding:14px 16px;background:#0f151e;min-height:0;overflow:hidden}
.strip{border-radius:10px;padding:7px 16px;font-size:18px;font-weight:600;line-height:1.35;display:flex;align-items:center;gap:10px;flex:0 0 auto}
.tb{width:100%;border-collapse:collapse;font-size:18px}
.tb td,.tb th{padding:5px 10px;border-bottom:1px solid #1e2634;vertical-align:top;text-align:left;line-height:1.35}
.tb.roomy td,.tb.roomy th{padding:8px 10px}
.tb th{color:#7d8998;font-size:16px;letter-spacing:.06em;text-transform:uppercase;font-weight:700}
</style>"""


def panel(inner, style=""):
    return {
        "type": "custom-html",
        "content": '<div class="sl" style="flex:1 1 0;min-height:0;display:flex;flex-direction:column;overflow:hidden;%s">%s%s</div>'
        % (style, SL, inner),
    }


def code_pane(path, badge, badge_cls, lines, flex="0 0 auto"):
    body = "\n".join(lines)
    return (
        '<div class="pane" style="flex:%s">'
        '<div class="pane-h"><span>%s</span><span class="bdg %s">%s</span></div>'
        '<pre class="code">%s</pre></div>' % (flex, path, badge_cls, badge, body)
    )


def E(s):
    return html.escape(s, quote=False)


# ═══════════════════════════════════ SLIDE 1 ═══════════════════════════════════
s1_chain = "".join(
    [
        '<div class="nd m"><b>Token</b><small>模型輸出的字串</small></div>',
        '<div class="ar">↓</div>',
        '<div class="nd m"><b>Tool Call</b><small>action proposal</small></div>',
        '<div class="ar">↓</div>',
        '<div class="nd r"><b>Runtime</b><small>harness 真的去做</small></div>',
        '<div class="ar">↓</div>',
        '<div class="nd g"><b>Evidence</b><small>observation 回到下一輪</small></div>',
    ]
)
s1 = panel(
    '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 292px;gap:40px;align-items:center">'
    '<div style="min-width:0">'
    '<div class="kk" style="color:#58a6ff">「帶你讀源碼」Track · 30 min</div>'
    '<h1 style="margin:18px 0 0;font-size:46px;line-height:1.28;font-weight:800;letter-spacing:-.01em;color:#e8edf5">'
    "從 Claude Code、Gemini CLI 與 Codex 認識 Harness</h1>"
    '<p style="margin:18px 0 0;font-size:22px;line-height:1.55;color:#9fb0c4">'
    "一個 Tool Call、兩個迴圈：<br>模型如何行動，人如何保持控制</p>"
    '<div style="margin-top:30px;border:1px solid #232c3b;border-radius:10px;background:#070a0f;padding:13px 18px;'
    'font-family:ui-monospace,Menlo,Consolas,monospace;font-size:19px;color:#c9d4e2;overflow:hidden;white-space:nowrap">'
    '<span style="color:#3fb950">$</span> 幫我找出這個 bug、修好它，然後執行測試。<span style="color:#58a6ff">▍</span></div>'
    "</div>"
    '<div style="display:flex;flex-direction:column;gap:8px;justify-content:center">%s</div>'
    "</div>" % s1_chain
)

# ══════════════════════════════ SLIDE 1B — 講者自我介紹 ══════════════════════════════
def _linkcard(color, name, url, note):
    return ('<div class="card" style="border-color:%s55;background:%s10;padding:14px 17px">'
            '<div style="font-size:19px;font-weight:750;color:%s">%s</div>'
            '<div style="margin-top:4px;font-family:ui-monospace,Menlo,monospace;font-size:17px;color:#8cc2ff">%s</div>'
            '<div style="margin-top:5px;font-size:16px;color:#9fb0c4;line-height:1.4">%s</div></div>'
            % (color, color, color, name, url, note))

s1b = panel(
    '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1.15fr 1fr;gap:34px;align-items:center">'
    '<div style="min-width:0">'
    '<div style="font-size:52px;font-weight:800;letter-spacing:-.02em;color:#e8edf5;line-height:1.1">Eric Lam</div>'
    '<div style="margin-top:10px;font-size:21px;color:#9fb0c4;line-height:1.5">'
    "人工智慧研究與模型開發，博士生</div>"
    '<div style="margin-top:22px;display:flex;flex-direction:column;gap:9px">%s</div></div>'
    '<div style="display:flex;flex-direction:column;gap:12px;min-width:0">%s%s</div></div>'
    '<div class="strip" style="margin-top:14px;background:rgba(88,166,255,.09);border:1px solid rgba(88,166,255,.32);color:#a5d0ff">'
    "今天我是以<b>訓練模型的人</b>的角度來讀這三份原始碼，不是這三套 runtime 的維護者。</div>"
    % (
        "".join(
            '<div style="display:flex;gap:11px;align-items:baseline;font-size:19px;color:#c3cddb;line-height:1.4">'
            '<span style="color:#58a6ff;flex:0 0 auto">•</span><span>%s</span></div>' % x
            for x in ["Pre-training、Post-training、長上下文",
                      "教模型使用工具，收 tool-use trajectory",
                      "開源貢獻"]
        ),
        _linkcard("#c2cbd8", "開源", "github.com/voidful", "平常寫的東西大多丟在這裡"),
        _linkcard("#3fb950", "Open Formosa", "openformosa.com", "在做的一個開放專案"),
    )
)

# ═══════════════════════════════════ SLIDE 2 ═══════════════════════════════════
s2_left = "".join(
    [
        '<div class="nd m" style="padding:16px 18px"><b>Pre-training</b><small>學會語言、程式碼、一般推理</small></div>',
        '<div class="ar">↓</div>',
        '<div class="nd m" style="padding:16px 18px"><b>Post-training</b><small>學會遵循指令、選工具、讀結果</small></div>',
        '<div class="ar">↓</div>',
        '<div class="nd r" style="padding:16px 18px"><b>Agent Runtime（Harness）</b><small>真正讀檔、執行、驗證、保存狀態</small></div>',
    ]
)
s2_q = "".join(
    '<div class="card" style="display:flex;gap:14px;align-items:center;padding:19px 20px">'
    '<div style="font-size:28px;font-weight:800;color:#e3b341;flex:0 0 auto">%d</div>'
    '<div class="q" style="font-size:20px">%s</div></div>' % (i + 1, t)
    for i, t in enumerate(
        [
            "模型怎麼知道 repo 現在有哪些檔案？",
            "模型怎麼<b style='color:#7ee787'>真的</b>跑 pytest，拿到 exit code？",
            "模型怎麼知道自己改對了？",
        ]
    )
)
s2 = panel(
    '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1.05fr 1fr;gap:32px;align-items:center">'
    '<div style="display:flex;flex-direction:column;gap:6px">%s</div>'
    '<div style="display:flex;flex-direction:column;gap:16px">'
    '<div class="kk">模型參數裡沒有答案的三個問題</div>%s</div></div>' % (s2_left, s2_q)
)

# ═════════════════════════ SLIDE 2A — Policy vs World ═════════════════════════
_learnable = [
    "何時需要使用工具", "如何選擇工具", "如何產生合法參數", "如何閱讀 Tool Result",
    "遇到失敗時如何重新規劃", "何時詢問使用者", "何時用測試驗證", "何時應該停止",
]
_external = [
    ("v", "現在真正有哪些工具"), ("r", "工具如何被執行"), ("v", "Repo 的最新狀態"),
    ("g", "stdout、stderr 與 Exit Code"), ("v", "Session 與 Tool History"),
    ("v", "Context Compaction"), ("p", "Permission、Sandbox、Credential"),
    ("g", "真實測試、Logs、Metrics 與 Traces"), ("p", "Checkpoint、Rollback 與 Audit"),
]
_DOT = ('<div style="display:flex;gap:10px;align-items:baseline;font-size:19px;color:#c3cddb;line-height:1.35">'
        '<span style="width:7px;height:7px;border-radius:99px;background:%s;flex:0 0 auto;'
        'transform:translateY(-3px)"></span><span>%s</span></div>')
s2a = panel(
    '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1.12fr;gap:20px;align-items:stretch">'
    '<div class="card" style="border-color:rgba(88,166,255,.42);display:flex;flex-direction:column;padding:16px 18px">'
    '<div class="kk" style="color:#8cc2ff">Post-training 教得會（policy）</div>'
    '<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:9px;justify-content:center;margin-top:10px">%s</div></div>'
    '<div class="card" style="border-color:rgba(173,183,196,.42);display:flex;flex-direction:column;padding:16px 18px">'
    '<div class="kk" style="color:#c2cbd8">只能由 Harness 提供（world）</div>'
    '<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:8px;justify-content:center;margin-top:10px">%s</div></div></div>'
    '<div class="strip" style="margin-top:13px;background:rgba(88,166,255,.09);border:1px solid rgba(88,166,255,.32);'
    'justify-content:center;font-size:22px;letter-spacing:.01em">'
    '<span style="color:#8cc2ff">Post-training teaches the policy;</span>'
    '<span style="color:#7ee787">Harness provides the world.</span></div>'
    % (
        "".join(_DOT % ("#58a6ff", t) for t in _learnable),
        "".join(_DOT % ({"v": "#bc8cff", "r": "#adb7c4", "g": "#3fb950", "p": "#e3b341"}[c], t) for c, t in _external),
    )
)

# ══════════════════════════════ SLIDE 2B — Harness 定義 ══════════════════════════════
_cap = [
    ("#bc8cff", "Context Assembly", "組裝 system prompt、專案指令、檔案、歷史與工具資訊", "p.13"),
    ("#58a6ff", "Agent Loop", "反覆進行 Model → Tool → Observation → Model", "p.10"),
    ("#adb7c4", "Tool Runtime", "驗證、排程，並執行 file、Shell、MCP 等工具", "p.8–9"),
    ("#e3b341", "Trust Boundary", "Permission、Approval、Policy、Sandbox、Credential", "p.9 · 15"),
    ("#bc8cff", "State Management", "Session、Memory、Compaction、Checkpoint、Recovery", "p.11–12"),
]
s2b = panel(
    '<div style="flex:0 0 auto;display:flex;align-items:center;gap:14px">'
    '<div style="flex:1;font-size:19px;line-height:1.45;color:#c3cddb">'
    'OpenAI 把 Codex Harness 描述為：<b style="color:#e8edf5">貫穿所有 Codex 介面的 agent loop 與執行邏輯</b>。</div>'
    '<div class="bdg sim" style="text-transform:none;letter-spacing:0">openai · unlocking the codex harness</div></div>'
    '<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:9px;justify-content:center;margin-top:12px">%s</div>'
    '<div class="strip" style="margin-top:12px;background:rgba(63,185,80,.10);border:1px solid rgba(63,185,80,.35);color:#7ee787">'
    "System Prompt 只是 Context Assembly 的一層。Prompt 變薄，另外四項不會消失。</div>"
    % "".join(
        '<div style="display:flex;align-items:center;gap:16px;border:1px solid %s55;background:%s12;'
        'border-radius:10px;padding:13px 18px">'
        '<div style="flex:0 0 236px;font-size:20px;font-weight:750;color:%s">%s</div>'
        '<div style="flex:1;font-size:18px;color:#c3cddb;line-height:1.4">%s</div>'
        '<div style="flex:0 0 78px;text-align:right;font-size:16px;color:#7d8998">%s</div></div>'
        % (c, c, c, n, d, tag)
        for c, n, d, tag in _cap
    )
)

# ═══════════════════════════════════ SLIDE 3 ═══════════════════════════════════
def repo_card(color, name, files, fns, q):
    fl = "".join(
        '<div style="font-family:ui-monospace,Menlo,Consolas,monospace;font-size:17px;color:#c9d4e2;'
        'margin-top:5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">%s</div>' % f
        for f in files
    )
    fnl = "".join(
        '<div style="font-family:ui-monospace,Menlo,Consolas,monospace;font-size:16px;color:%s;'
        'margin-top:6px;line-height:1.3;overflow-wrap:break-word">%s</div>' % (color, f)
        for f in fns
    )
    return (
        '<div class="card" style="display:flex;flex-direction:column;padding:16px 18px">'
        '<div style="font-size:20px;font-weight:700;color:%s">%s</div>%s'
        '<div style="margin-top:13px;padding-top:11px;border-top:1px solid #1e2634">'
        '<div class="kk" style="font-size:14px">要讀的函式</div>%s</div>'
        '<div style="margin-top:auto;padding-top:13px;font-size:17px;line-height:1.45;color:#9fb0c4">%s</div>'
        "</div>" % (color, name, fl, fnl, q)
    )


s3_cards = (
    repo_card("#8cc2ff", "Gemini CLI", ["core/turn.ts", "scheduler/scheduler.ts"],
              ["Turn.run()", "handlePendingFunctionCall()", "Scheduler._processToolCall()"],
              "Function call 怎麼變成 tool request？")
    + repo_card("#f0c674", "OpenAI Codex", ["session/turn.rs", "tools/parallel.rs"],
                ["run_turn()", "run_auto_compact()", "ToolCallRuntime"],
                "一個 turn 裡發生了幾次推論？")
    + repo_card("#d2b3ff", "Claude Agent SDK", ["query.py", "_internal/client.py"],
                ["query()", "InternalClient.process_query()", "SubprocessCLITransport"],
                "這一輪的 context 是誰組的？")
)
s3_flow = ('<div class="ar">→</div>').join(
    '<div class="nd %s" style="flex:1;text-align:center;align-items:center;padding:8px 10px">'
    '<b>%s</b><small>%s</small></div>' % (c, en, zh)
    for c, en, zh in [
        ("m", "Model output", "模型吐出字串"),
        ("r", "Tool request", "變成一筆請求"),
        ("p", "Policy", "准不准做"),
        ("r", "Execution", "真的去跑"),
        ("g", "Observation", "結果送回模型"),
    ]
)
s3 = panel(
    '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px">%s</div>'
    '<div style="flex:0 0 auto;margin-top:18px">'
    '<div class="kk" style="margin-bottom:8px">上一頁那張圖，接下來要在這條資料流上逐段驗證</div>'
    '<div style="display:flex;gap:8px;align-items:stretch">%s</div></div>' % (s3_cards, s3_flow)
)

# ═══════════════════════════════════ SLIDE 4 ═══════════════════════════════════
def loop_box(title, color, cls, steps, freq):
    body = ('<div class="ar" style="font-size:16px">↓</div>').join(
        '<div class="nd %s" style="font-size:18px;padding:8px 13px;text-align:center;align-items:center">%s</div>'
        % (cls, t) for t in steps
    )
    return (
        '<div class="card" style="display:flex;flex-direction:column;border-color:%s55;padding:16px 18px">'
        '<div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px">'
        '<div style="font-size:21px;font-weight:750;color:%s">%s</div>'
        '<div style="font-size:16px;color:#7d8998">%s</div></div>'
        '<div style="margin-top:10px;display:flex;flex-direction:column;gap:1px">%s</div>'
        '<div style="margin-top:8px;font-size:17px;color:%s;text-align:center">↻ 回到第一步</div>'
        "</div>" % (color, color, title, freq, body, color)
    )


s4 = panel(
    '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:center">%s%s</div>'
    '<div style="flex:0 0 auto;margin-top:14px;border:1px solid rgba(188,140,255,.4);background:rgba(188,140,255,.08);'
    'border-radius:10px;padding:12px 18px;display:flex;align-items:center;gap:16px">'
    '<div style="font-size:19px;font-weight:750;color:#d2b3ff;flex:0 0 auto">Control Plane</div>'
    '<div style="font-size:19px;color:#c3cddb;line-height:1.4">你是誰 · 有哪把金鑰 · 能碰哪些檔案 · 花多少錢 · 留什麼紀錄 · 出事怎麼救</div></div>'
    % (
        loop_box("Agent Loop", "#58a6ff", "m",
                 ["Context → Model Action", "Runtime 執行", "Observation 回填", "再推論"],
                 "高頻 · 每秒數次"),
        loop_box("Human Loop", "#e3b341", "p",
                 ["Goal → Scope", "Preview / Evidence", "Approve · Steer · Reject", "Accept / Escalate"],
                 "低頻 · 風險驅動"),
    )
)

# ═══════════════════════════════════ SLIDE 5 ═══════════════════════════════════
s5_pane = code_pane(
    "packages/core/src/core/turn.ts",
    "excerpt · main branch",
    "",
    [
        '<span class="cm">// Turn.run()</span>',
        '<span class="k">for await</span> (<span class="k">const</span> streamEvent <span class="k">of</span> responseStream) {',
        '  <span class="k">const</span> resp = streamEvent.value',
        '  <span class="k">const</span> text = <span class="fn">getResponseText</span>(resp)',
        '  <span class="k">if</span> (text) <span class="k">yield</span> { type: GeminiEventType.Content, value: text, traceId }',
        '  <span class="cm">// Handle function calls (requesting tool execution)</span>',
        '  <span class="k">const</span> <span class="hb">functionCalls</span> = resp.functionCalls ?? []',
        '  <span class="k">for</span> (<span class="k">const</span> fnCall <span class="k">of</span> <span class="hb">functionCalls</span>) {',
        '    <span class="k">const</span> event = <span class="k">this</span>.<span class="ha">handlePendingFunctionCall</span>(fnCall, traceId)',
        '    <span class="k">if</span> (event) <span class="k">yield</span> event',
        "  }",
        '<span class="cm">// ── 同檔 · Turn.handlePendingFunctionCall() ──</span>',
        '<span class="k">const</span> toolCallRequest: ToolCallRequestInfo = { callId, name, args, display, traceId }',
        '<span class="k">this</span>.pendingToolCalls.<span class="fn">push</span>(toolCallRequest)',
        '<span class="k">return</span> { type: GeminiEventType.<span class="hg">ToolCallRequest</span>, value: toolCallRequest }',
    ],
)
s5 = panel(
    "%s"
    '<div class="strip" style="margin-top:10px;background:rgba(88,166,255,.10);border:1px solid rgba(88,166,255,.35);color:#a5d0ff">'
    "<span>模型吐出來的還是字串</span><span style='color:#5f6b7a'>→</span><span>Harness 把它變成一筆待處理的請求</span>"
    "<span style='margin-left:auto;color:#7d8998;font-weight:500;font-size:17px'>這一步還沒有碰到你的檔案</span></div>"
    % s5_pane
)

# ═══════════════════════════════════ SLIDE 6 ═══════════════════════════════════
s6_states = "".join(
    [
        '<div class="nd r" style="flex:1;align-items:center;text-align:center"><b>Validating</b></div><div class="ar">→</div>',
        '<div class="nd r" style="flex:1;align-items:center;text-align:center"><b>BeforeTool<br>Hook</b></div><div class="ar">→</div>',
        '<div class="nd p" style="flex:1.15;align-items:center;text-align:center"><b>Policy Check</b><small>allow · deny · ask_user</small></div><div class="ar">→</div>',
        '<div class="nd p" style="flex:1;align-items:center;text-align:center"><b>Confirmation</b><small>人類決定</small></div><div class="ar">→</div>',
        '<div class="nd r" style="flex:1;align-items:center;text-align:center"><b>Scheduled</b></div><div class="ar">→</div>',
        '<div class="nd g" style="flex:1;align-items:center;text-align:center"><b>Executing</b></div>',
    ]
)
s6_code = code_pane(
    "packages/core/src/scheduler/scheduler.ts · _processToolCall()",
    "simplified · 依原始碼結構重寫",
    "sim",
    [
        '<span class="k">const</span> hookResult = <span class="k">await</span> <span class="fn">evaluateBeforeToolHook</span>(...)',
        '<span class="k">const</span> policy     = <span class="k">await</span> <span class="fn">checkPolicy</span>(...)',
        '<span class="k">if</span> (policy === <span class="hx">DENY</span>)      <span class="k">return</span> <span class="fn">errorResult</span>(...)',
        '<span class="k">if</span> (policy === <span class="ha">ASK_USER</span>)  outcome = <span class="k">await</span> <span class="fn">resolveConfirmation</span>(...)',
        '<span class="k">if</span> (outcome === <span class="hx">Cancel</span>) { <span class="fn">cancelAllQueued</span>(); <span class="k">return</span> }',
        '<span class="fn">updateStatus</span>(callId, <span class="hg">Scheduled</span>)   <span class="cm">// 只有到這裡才排得進執行佇列</span>',
    ],
)
s6 = panel(
    '<div style="flex:0 0 auto;display:flex;gap:7px;align-items:stretch">%s</div>'
    '<div style="height:14px;flex:0 0 auto"></div>%s'
    '<div class="strip" style="margin-top:12px;background:rgba(227,179,65,.10);border:1px solid rgba(227,179,65,.35);color:#f0c674">'
    "<span>Tool call 會卡在 Confirmation。你不點，它進不了 Executing。</span>"
    "<span style='margin-left:auto;color:#a9986a;font-weight:500;font-size:17px'>人在流程裡面，不在旁邊</span></div>"
    % (s6_states, s6_code)
)

# ═══════════════════════════════════ SLIDE 7 ═══════════════════════════════════
s7_code = code_pane(
    "codex-rs/core/src/session/turn.rs · run_turn()",
    "simplified · 依原始碼結構重寫",
    "sim",
    [
        '<span class="cm">// 每次 sampling，模型可能回 function call，也可能回 assistant message。</span>',
        '<span class="cm">// 若是 function call：執行它，把 output 放進下一次 sampling request。</span>',
        '<span class="k">loop</span> {',
        '    <span class="k">let</span> output = <span class="fn">run_sampling_request</span>(..).<span class="k">await</span>?;',
        '    <span class="k">let</span> <span class="hb">needs_follow_up</span> = output.model_needs_follow_up || has_pending_input;',
        '    <span class="k">if</span> !<span class="hb">needs_follow_up</span> {',
        '        last_agent_message = output.last_agent_message;   <span class="cm">// turn 結束</span>',
        '        <span class="k">break</span>;',
        "    }",
        '    <span class="cm">// 否則：執行 tool call，把 output 加回 conversation，再跑一次 sampling</span>',
    ],
)
s7_formula = (
    '<div style="display:flex;gap:10px;align-items:stretch;margin-top:10px;flex:0 0 auto">%s</div>'
    % "".join(
        '<div class="card" style="flex:%s;padding:9px 14px;border-color:%s;display:flex;align-items:baseline;gap:10px;white-space:nowrap;overflow:hidden">'
        '<span style="color:%s;flex:0 0 auto;font-size:17px;font-weight:700">%s</span>'
        '<span style="font-family:ui-monospace,Menlo,monospace;font-size:18px;color:%s;overflow:hidden;text-overflow:ellipsis">%s</span></div>'
        % (fl, bd, cl, lb, cl, fm)
        for fl, bd, cl, lb, fm in [
            ("1", "rgba(88,166,255,.38)", "#8cc2ff", "模型決定", "a_t ~ πθ(a|c_t)"),
            ("1.15", "rgba(63,185,80,.38)", "#7ee787", "環境回應", "o_t+1 = Harness(a_t)"),
            ("1.6", "rgba(188,140,255,.38)", "#d2b3ff", "更新記憶", "c_t+1 = Update(c_t,a_t,o_t+1)"),
        ]
    )
)
_s7_bridge = (
    '<div style="flex:0 0 auto;font-size:19px;line-height:1.4;color:#9fb0c4;margin-bottom:10px">'
    '模型吐完 token，<b style="color:#c3cddb">那一次推論就結束了</b>，它不會停在那裡等 pytest 跑完。'
    '工具跑完之後，結果在 harness 手上。要讓模型看到，只能<b style="color:#8cc2ff">再呼叫它一次</b>。</div>'
)
s7 = panel(
    "%s%s%s"
    '<div class="strip" style="margin-top:10px;background:rgba(88,166,255,.10);border:1px solid rgba(88,166,255,.35);color:#a5d0ff">'
    "<span>你按一次 Enter，模型其實被呼叫了很多次。這段來回就叫一次 rollout。</span>"
    "<span style='margin-left:auto;color:#7d8998;font-weight:500;font-size:17px'>上面三張卡是同一件事的 RL 講法</span></div>"
    % (_s7_bridge, s7_code, s7_formula)
)

# ═══════════════════════════════════ SLIDE 8 ═══════════════════════════════════
s8_gauge = (
    '<div style="flex:0 0 auto">'
    '<div style="display:flex;justify-content:space-between;font-size:17px;color:#8b98a8;margin-bottom:6px">'
    "<span>context window</span><span style='color:#ff9d97'>token_limit_reached</span></div>"
    '<div style="height:24px;border:1px solid #232c3b;border-radius:6px;background:#070a0f;overflow:hidden;display:flex">'
    '<div style="width:34%;background:rgba(88,166,255,.45)"></div>'
    '<div style="width:31%;background:rgba(63,185,80,.40)"></div>'
    '<div style="width:23%;background:rgba(188,140,255,.42)"></div>'
    '<div style="width:12%;background:rgba(248,81,73,.55)"></div></div>'
    '<div style="display:flex;gap:18px;margin-top:7px;font-size:16px;color:#9fb0c4">'
    "<span style='color:#8cc2ff'>■ 指令與計畫</span><span style='color:#7ee787'>■ tool results</span>"
    "<span style='color:#d2b3ff'>■ 中間狀態</span><span style='color:#ff9d97'>■ 溢出</span></div></div>"
)
s8_code = code_pane(
    "codex-rs/core/src/session/turn.rs · auto compaction",
    "simplified · 依原始碼結構重寫",
    "sim",
    [
        '<span class="k">let</span> token_status = <span class="fn">context_window_token_status</span>(..).<span class="k">await</span>;',
        '<span class="k">let</span> <span class="hx">token_limit_reached</span> = token_status.token_limit_reached;',
        '<span class="k">let</span> should_roll_over = needs_follow_up &amp;&amp; (new_context_window_request || <span class="hx">token_limit_reached</span>);',
        '<span class="k">if</span> should_roll_over {',
        '    <span class="fn">run_auto_compact</span>(.., CompactionReason::<span class="hv">ContextLimit</span>, ..).<span class="k">await</span>?;',
        '    <span class="k">continue</span>;                       <span class="cm">// 壓縮完，rollout 繼續</span>',
        "}",
    ],
)
s8 = panel(
    "%s<div style='height:16px;flex:0 0 auto'></div>%s"
    '<div class="strip" style="margin-top:12px;background:rgba(188,140,255,.10);border:1px solid rgba(188,140,255,.35);color:#d2b3ff">'
    "<span>壓縮完不是重來。同一段 rollout 帶著新視窗接下去。</span>"
    "<span style='margin-left:auto;color:#8d7fa5;font-weight:500;font-size:17px'>那新視窗裡裝了什麼？下一頁</span></div>"
    % (s8_gauge, s8_code)
)

# ══════════════════════ SLIDE 8B — compaction 留什麼丟什麼 ══════════════════════
def _seg(w, c, label=""):
    return ('<div style="width:%s;background:%s;display:flex;align-items:center;justify-content:center;'
            'font-size:14px;color:#0b0f16;font-weight:700;overflow:hidden;white-space:nowrap">%s</div>' % (w, c, label))

_bar_before = (
    '<div style="display:flex;align-items:center;gap:14px">'
    '<div style="flex:0 0 76px;font-size:17px;color:#9fb0c4;text-align:right">壓縮前</div>'
    '<div style="flex:1;height:30px;border:1px solid #232c3b;border-radius:6px;overflow:hidden;display:flex">%s</div></div>'
    % (_seg("16%", "rgba(88,166,255,.55)", "指令")
       + _seg("46%", "rgba(63,185,80,.50)", "tool results")
       + _seg("26%", "rgba(188,140,255,.52)", "中間狀態")
       + _seg("12%", "rgba(248,81,73,.62)", "溢出"))
)
_bar_after = (
    '<div style="display:flex;align-items:center;gap:14px;margin-top:9px">'
    '<div style="flex:0 0 76px;font-size:17px;color:#9fb0c4;text-align:right">壓縮後</div>'
    '<div style="flex:1;height:30px;display:flex"><div style="width:38%%;border:1px solid #232c3b;'
    'border-radius:6px;overflow:hidden;display:flex">%s</div></div></div>'
    % (_seg("34%", "rgba(88,166,255,.55)", "使用者訊息")
       + _seg("40%", "rgba(188,140,255,.52)", "compaction item")
       + _seg("26%", "rgba(63,185,80,.50)", "最近項目"))
)

def _ansbox(color, q, items, foot=""):
    li = "".join(
        '<div style="display:flex;gap:10px;align-items:baseline;font-size:18px;color:#c3cddb;'
        'line-height:1.45;margin-top:11px"><span style="color:%s;flex:0 0 auto">•</span><span>%s</span></div>' % (color, x)
        for x in items
    )
    ft = ('<div style="margin-top:auto;padding-top:14px;border-top:1px solid rgba(255,255,255,.07);'
          'font-size:16px;color:#8b98a8;line-height:1.45">%s</div>' % foot) if foot else ""
    return ('<div class="card" style="flex:1;border-color:%s55;background:%s10;padding:15px 17px;'
            'display:flex;flex-direction:column;min-height:0">'
            '<div style="font-size:21px;font-weight:750;color:%s">%s</div>%s%s</div>'
            % (color, color, color, q, li, ft))

s8b = panel(
    "%s%s"
    '<div style="flex:1;min-height:0;display:flex;gap:14px;margin-top:16px;align-items:stretch">%s%s%s</div>'
    '<div class="strip" style="margin-top:12px;background:rgba(248,81,73,.10);border:1px solid rgba(248,81,73,.35);color:#ff9d97">'
    "那個 compaction item 是加密的、opaque、由伺服器產生。你的 agent 記下了什麼，你自己讀不到。</div>"
    % (
        _bar_before, _bar_after,
        _ansbox("#3fb950", "留下什麼？",
                ["使用者訊息", "最近的幾個項目", "一個 compaction item（加密摘要）"],
                "官方原話：壓縮後的視窗通常不只有那個 compaction item，還會留下前一輪的部分項目。"),
        _ansbox("#f85149", "丟掉什麼？",
                ["舊的 assistant 回覆", "之前的 tool result", "早先讀進來的檔案內容"],
                "官方 latency tip 直接建議：最近一個 compaction item 之前的東西可以整批丟掉。"),
        _ansbox("#bc8cff", "怎麼接下去？",
                ["新視窗 = 摘要 + 保留的項目", "回到 <code>run_turn()</code> 的 <code>continue</code>", "同一段 rollout，沒有中斷"],
                "代價是：每壓縮一次，早先累積的細節就少一層。長 session 的品質下降來自這裡。"),
    )
)

# ═══════════════════════════════════ SLIDE 9 ═══════════════════════════════════
s9_code = code_pane(
    "src/claude_agent_sdk/_internal/client.py · Query(...)",
    "simplified · 依原始碼結構重寫",
    "sim",
    [
        'q = <span class="fn">Query</span>(transport,',
        '   <span class="hv">system_prompt</span>=..,    <span class="cm"># 要不要用內建的、要不要加自己的</span>',
        '   <span class="hv">setting_sources</span>=..,  <span class="cm"># 專案 / 使用者 / 本機設定要不要讀</span>',
        '   <span class="hv">agents</span>=.., <span class="hv">skills</span>=.., <span class="ha">hooks</span>=..,  <span class="cm"># 掛在同一個入口</span>',
        '   can_use_tool=..)',
    ],
)
_ctx_layers = [
    ("#8b98a8", "base system prompt", "harness 內建，你通常看不到"),
    ("#bc8cff", "CLAUDE.md · 專案指令", "每一輪都送"),
    ("#bc8cff", "Skills", "用到才載入，progressive disclosure"),
    ("#bc8cff", "Memory · References", "跨 session 帶過來的東西"),
    ("#8b98a8", "工具描述", "每個工具的說明也佔 token"),
    ("#3fb950", "對話歷史 + tool results", "跑愈久這塊愈大"),
]
s9_stack = (
    '<div style="flex:1;min-height:0;overflow:hidden;display:flex;flex-direction:column;gap:4px;margin-top:11px;justify-content:center">%s</div>'
    % "".join(
        '<div style="display:flex;align-items:center;gap:12px;border-left:4px solid %s;background:%s10;'
        'border-radius:0 8px 8px 0;padding:6px 14px">'
        '<div style="flex:0 0 272px;font-size:18px;font-weight:650;color:%s;line-height:1.3">%s</div>'
        '<div style="flex:1;font-size:17px;color:#9fb0c4;line-height:1.3">%s</div></div>' % (c, c, c, n, d)
        for c, n, d in _ctx_layers
    )
)
s9 = panel(
    "%s%s"
    '<div class="strip" style="margin-top:12px;background:rgba(188,140,255,.10);border:1px solid rgba(188,140,255,.35);color:#d2b3ff">'
    "<span>這幾層會互相重複，甚至互相衝突。</span>"
    "<span style='margin-left:auto;color:#8d7fa5;font-weight:500;font-size:17px'>第 16 頁那個 80%%，砍的就是最上面那一層</span></div>"
    % (s9_code, s9_stack)
)

# ══════════════════════════ SLIDE 9B — 三套 CLI 的 harness 差異 ══════════════════════════
# cap, 中文提問, 顏色, Gemini, Codex, Claude, 哪一欄標紅
_cmp_rows = [
    ("原始碼公開到哪", "你讀得到多少", "#7d8998",
     "核心全公開", "核心全公開", "只有 SDK，CLI 是打包的", 2),
    ("Context Assembly", "這一輪送什麼給模型", "#bc8cff",
     "組裝邏輯在 core，讀得到", "專案規則寫在 AGENTS.md", "分四層，會互相衝突", -1),
    ("Agent Loop", "誰決定要不要再跑一輪", "#8cc2ff",
     "Turn 只吐事件，迴圈在外層", "迴圈就寫在 run_turn 裡", "看不到", 2),
    ("Tool Runtime", "工具實際在哪裡執行", "#c2cbd8",
     "scheduler 排程，同一個行程", "可平行、可取消", "交給另一個行程跑", -1),
    ("Trust Boundary", "誰決定這件事能不能做", "#e3b341",
     "允許／拒絕／問人，全在本機", "本機規則 ＋ auto-review", "本機 hook ＋ 伺服器分類器", 2),
    ("State Management", "跑很久之後記憶怎麼辦", "#bc8cff",
     "太長就壓縮", "自動壓縮，摘要是加密的", "可以 resume 舊 session", 1),
]
s9b = panel(
    '<div style="flex:1;min-height:0;overflow:hidden;display:flex;align-items:center">'
    '<table class="tb roomy" style="width:100%%">'
    "<thead><tr><th style='width:25%%'></th><th style='color:#8cc2ff'>Gemini CLI</th>"
    "<th style='color:#f0c674'>OpenAI Codex</th><th style='color:#d2b3ff'>Claude Code</th></tr></thead>"
    "<tbody>%s</tbody></table></div>"
    '<div class="strip" style="margin-top:12px;background:rgba(227,179,65,.10);border:1px solid rgba(227,179,65,.35);color:#f0c674">'
    "五個能力三家都有。差別是：<b>哪一段被搬到伺服器上</b>，你就讀不到，也改不了。</div>"
    % "".join(
        "<tr><td><div style='color:%s;font-weight:700;font-size:17px;line-height:1.25'>%s</div>"
        "<div style='color:#7d8998;font-size:15px;line-height:1.3;margin-top:2px'>%s</div></td>%s</tr>"
        % (color, cap, ask,
           "".join("<td style='font-size:17px;color:%s;font-weight:%s'>%s</td>"
                   % ("#ff9d97" if i == hot else "#c3cddb", 700 if i == hot else 400, v)
                   for i, v in enumerate([g, c, cl])))
        for cap, ask, color, g, c, cl, hot in _cmp_rows
    )
)

# ═══════════════════════════════════ SLIDE 10 ═══════════════════════════════════
s10_bad = (
    '<div class="card" style="flex:1;border-color:rgba(248,81,73,.4);display:flex;flex-direction:column;padding:15px 17px">'
    '<div class="kk" style="color:#ff9d97">不好的 Human Harness</div>'
    '<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:9px">'
    '<div style="border-radius:9px;background:rgba(88,166,255,.10);border:1px solid rgba(88,166,255,.3);'
    'padding:10px 14px;font-size:19px;color:#a5d0ff;line-height:1.4">Agent：「完成了，所有測試都通過。」</div>'
    '<div style="border-radius:9px;background:rgba(248,81,73,.10);border:1px solid rgba(248,81,73,.35);'
    'padding:10px 14px;font-size:19px;color:#ff9d97;line-height:1.4">Human：「看起來很合理，Merge。」</div>'
    '<div style="font-size:18px;color:#9fb0c4;line-height:1.45">流暢、有信心的語氣，不是任務完成的證據。</div>'
    "</div></div>"
)
s10_good = (
    '<div class="card" style="flex:1.05;border-color:rgba(63,185,80,.4);display:flex;flex-direction:column;padding:15px 17px">'
    '<div class="kk" style="color:#7ee787">好的 Human Harness 要看得到</div>'
    '<div style="flex:1;min-height:0;margin-top:10px;display:grid;grid-template-columns:1fr 1fr;'
    'gap:10px 16px;align-content:center">%s</div></div>'
    % "".join(
        '<div style="display:flex;gap:9px;align-items:baseline;font-size:19px;color:#c3cddb;line-height:1.3">'
        '<span style="color:#3fb950;flex:0 0 auto">✓</span><span>%s</span></div>' % t
        for t in [
            "Changed files", "Exact commands", "Exit codes", "Tests executed",
            "External side effects", "Unresolved assumptions", "Rollback path", "誰有權批准",
        ]
    )
)
s10_stats = (
    '<div style="flex:0 0 auto;margin-top:12px;display:flex;gap:11px">%s</div>'
    '<div style="flex:0 0 auto;margin-top:7px;font-size:16px;color:#7d8998;line-height:1.4">'
    'Anthropic 2026-08 自家研究（n=1,053 付費測試者）。他們的分類器<b style="color:#9fb0c4">刻意剝掉 Claude 的說明文字</b>，'
    "只看實際下了什麼指令；官方仍建議 production 變更由人審查。</div>"
    % "".join(
        '<div class="card" style="flex:1;padding:10px 14px;border-color:%s44;background:%s10">'
        '<div style="font-size:27px;font-weight:800;color:%s;letter-spacing:-.02em;line-height:1.1">%s</div>'
        '<div style="margin-top:3px;font-size:16px;color:#9fb0c4;line-height:1.35">%s</div></div>'
        % (c, c, c, v, d)
        for c, v, d in [
            ("#f85149", "97%", "permission prompt 被批准；但 plan 有 39% 被拒"),
            ("#e3b341", "13.6% → 89%", "危險指令攔截率：人 vs 分類器"),
            ("#f85149", "62%", "使用者用過 bypass 或「不要再問」"),
        ]
    )
)
s10 = panel(
    '<div style="flex:1;min-height:0;display:flex;gap:18px;align-items:stretch">%s%s</div>%s'
    '<div class="strip" style="margin-top:11px;background:rgba(248,81,73,.10);border:1px solid rgba(248,81,73,.35);color:#ff9d97">'
    "Human instruction 不是自動合法授權；Agent self-report 也不是完成證據。</div>"
    % (s10_bad, s10_good, s10_stats)
)

# ═══════════════════════════════════ SLIDE 11 ═══════════════════════════════════
def _cutcol(color, title, badge, items, foot):
    li = ('<div style="flex:1;min-height:0;overflow:hidden;display:flex;flex-direction:column;'
          'gap:11px;justify-content:center">%s</div>') % "".join(
        ('<div><div style="font-family:ui-monospace,Menlo,monospace;font-size:15px;color:#8b98a8;'
         'line-height:1.3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">%s</div>'
         '<div style="font-size:17px;color:#c3cddb;line-height:1.35;margin-top:2px">'
         '<b style="color:%s">%s</b><span style="color:#6b7b90"> → </span>%s</div></div>') % (b, color, a, c)
         if c else
        '<div style="font-size:18px;color:#c3cddb;line-height:1.4">'
        '<span style="color:%s">%s</span><span style="color:#6b7b90"> → </span>%s</div>' % (color, a, b)
        for a, b, c in items
    )
    return (
        '<div class="card" style="flex:1;border-color:%s55;background:%s10;padding:15px 17px;'
        'display:flex;flex-direction:column;min-height:0">'
        '<div style="font-size:20px;font-weight:750;color:%s">%s</div>'
        '<div style="margin-top:3px;font-size:15px;color:#7d8998">%s</div>%s'
        '<div style="margin-top:auto;padding-top:12px;border-top:1px solid rgba(255,255,255,.07);'
        'font-size:16px;color:#8b98a8;line-height:1.4">%s</div></div>'
        % (color, color, color, title, badge, li, foot)
    )

s11 = panel(
    '<div style="flex:1;min-height:0;display:flex;gap:16px;align-items:stretch">%s%s</div>'
    '<div class="strip" style="margin-top:12px;background:rgba(63,185,80,.10);border:1px solid rgba(63,185,80,.35);'
    'color:#7ee787;justify-content:center;font-size:21px">'
    "你可以刪掉一段字。你刪不掉一個 <code style=\'color:#ff7b72\'>loop</code>。</div>"
    % (
        _cutcol("#f85149", "砍掉的：寫給模型看的字",
                "&gt;80% base system prompt · Anthropic 2026-07",
                [("硬規則", "IMPORTANT: 改檔案前一定要先讀過", "讓模型自己判斷"),
                 ("工具教學", "用 Bash 前先 cd 到專案根目錄，例如…", "寫進 tool description"),
                 ("一次講完", "Code review 流程：1. 看 diff 2. 看測試…", "需要時才載入 Skill"),
                 ("重複叮嚀", "同一條規則 CLAUDE.md 又寫了一次", "只留一份")],
                "coding evals 無可量測退步。灰字是類型示意，不是原文；也不是 80% 的 context、tools 或 runtime 消失。"),
        _cutcol("#3fb950", "砍不掉的：程式碼",
                "這四項，第 9 到 14 頁我們都讀過原始碼",
                [("Agent Loop", "<code>loop { .. }</code> 就在 run_turn 裡　p.10", None),
                 ("Tool Runtime", "Validating → Policy → Executing 狀態機　p.9", None),
                 ("Trust Boundary", "policy 三值 ＋ 伺服器分類器　p.9 · 14", None),
                 ("State Management", "<code>run_auto_compact()</code>　p.11", None)],
                "刪 prompt 不會讓這四段程式碼消失，它們根本不是文字。"),
    )
)

# ═══════════════════════════════════ SLIDE 12 ═══════════════════════════════════
s12_bad = (
    '<div class="card" style="flex:0 0 300px;border-color:rgba(248,81,73,.4);display:flex;flex-direction:column">'
    '<div class="kk" style="color:#ff9d97">不要只收乾淨成功路徑</div>'
    '<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:8px;justify-content:center">'
    '<div class="nd m" style="font-size:18px">User Request</div>'
    '<div class="ar">↓</div>'
    '<div class="nd m" style="font-size:18px">Perfect Tool Call</div>'
    '<div class="ar">↓</div>'
    '<div class="nd m" style="font-size:18px">Final Answer</div></div>'
    '<div style="margin-top:auto;padding-top:14px;font-size:17px;color:#9fb0c4;line-height:1.45">'
    "模型只學會模仿理想動作，沒學會怎麼從錯誤裡回來。</div></div>"
)
_traj = [
    ("m", "Tool Selection"),
    ("m", "Tool Arguments"),
    ("g", "Tool Result"),
    ("x", "Failure"),
    ("p", "Permission Denied"),
    ("m", "Replanning"),
    ("v", "Context Compaction"),
    ("g", "Verification"),
    ("r", "Stop"),
]
s12_good = (
    '<div class="card" style="flex:1;border-color:rgba(63,185,80,.4);display:flex;flex-direction:column;min-height:0">'
    '<div class="kk" style="color:#7ee787">要收完整 Trajectory（含失敗與拒絕）</div>'
    '<div style="flex:1;min-height:0;display:flex;flex-wrap:wrap;gap:9px;align-items:center;align-content:center">%s</div>'
    '<div style="padding-top:14px;border-top:1px solid #1e2634;display:flex;gap:10px">%s</div></div>'
    % (
        "".join(
            '<div class="nd %s" style="font-size:18px;padding:7px 12px">%s</div>%s'
            % (c, t, '<div class="ar" style="font-size:17px">→</div>' if i < len(_traj) - 1 else "")
            for i, (c, t) in enumerate(_traj)
        ),
        "".join(
            '<div style="flex:1;text-align:center;border:1px solid #232c3b;border-radius:8px;padding:8px 4px;'
            'font-size:16px;color:#c3cddb;line-height:1.35">%s</div>' % t
            for t in ["真的做完了嗎", "有沒有動到不該動的", "花了多少時間和錢", "失敗後爬得起來嗎"]
        ),
    )
)
s12 = panel('<div style="flex:1;min-height:0;display:flex;gap:20px;align-items:stretch">%s%s</div>' % (s12_bad, s12_good))

# ═══════════════════════════════════ SLIDE 13 ═══════════════════════════════════
_recap = [
    ("#8cc2ff", "Gemini CLI", "p.8–9", "模型只是<b>提出</b>一個 tool call。<br>要不要執行，是 policy 跟你決定的。"),
    ("#f0c674", "OpenAI Codex", "p.10–12", "一次 Enter，模型被呼叫很多次。<br>記憶會被壓縮，摘要你還讀不到。"),
    ("#d2b3ff", "Claude Code", "p.13", "送進模型的不是一段 prompt，<br>是好幾層疊起來的。刪掉一層，其他四個能力還在。"),
]
s13 = panel(
    '<div style="flex:0 0 auto;display:flex;gap:14px">%s</div>'
    '<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center;'
    'justify-content:center;text-align:center">'
    '<div style="font-size:52px;font-weight:800;letter-spacing:-.02em;line-height:1.25;color:#e8edf5">'
    'Prompt 可以變薄，<span style="color:#7ee787">責任不能變薄</span>。</div>'
    '<div style="margin-top:20px;font-size:21px;line-height:1.6;color:#9fb0c4;max-width:900px;text-wrap:balance">'
    "模型決定下一步做什麼。Harness 決定那一步<b style='color:#c3cddb'>能不能做</b>、"
    "做完<b style='color:#c3cddb'>看不看得到</b>、出事<b style='color:#c3cddb'>救不救得回來</b>。</div>"
    '<div style="margin-top:18px;font-size:19px;color:#7d8998;letter-spacing:.02em">'
    "Delegation is not abdication.　委派工作，不等於委派責任。</div></div>"
    % "".join(
        '<div class="card" style="flex:1;border-color:%s55;background:%s10;padding:13px 16px">'
        '<div style="display:flex;align-items:baseline;gap:8px">'
        '<div style="font-size:19px;font-weight:750;color:%s">%s</div>'
        '<div style="font-size:15px;color:#7d8998">%s</div></div>'
        '<div style="margin-top:7px;font-size:17px;color:#c3cddb;line-height:1.45">%s</div></div>' % (c, c, c, n, pg, d)
        for c, n, pg, d in _recap
    )
)

# ═══════════════════════════════════ APPENDIX A ═══════════════════════════════════
_col_code = [
    ("Gemini CLI", "github.com/google-gemini/gemini-cli", "core/turn.ts · scheduler/scheduler.ts"),
    ("OpenAI Codex", "github.com/openai/codex", "session/turn.rs · tools/parallel.rs"),
    ("Claude Agent SDK", "github.com/anthropics/claude-agent-sdk-python", "query.py · client.py · subprocess_cli.py"),
]
_col_oai = [
    ("Codex agent loop", "openai.com/index/unrolling-the-codex-agent-loop/"),
    ("Codex App Server", "openai.com/index/unlocking-the-codex-harness/"),
    ("Compaction 官方文件", "developers.openai.com/api/docs/guides/compaction"),
    ("Harness Engineering", "openai.com/index/harness-engineering/"),
]
_col_other = [
    ("Context Engineering（>80% prompt）", "claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models"),
    ("Dynamic Workflows", "claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code"),
    ("Auto mode 成為預設（2026-08-07）", "claude.com/blog/auto-mode-default-in-claude-code"),
    ("Auto mode 分類器 · server-side probe", "anthropic.com/engineering/claude-code-auto-mode"),
    ("cli.js.map 外流報導（2026-03-31）", "infoq.com/news/2026/04/claude-code-source-leak"),
    ("Antigravity CLI 轉換（2026-05-19）", "developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/"),
]
def _entry(name, url, note=None):
    s = ('<div style="margin-top:8px"><div style="font-size:16px;font-weight:700;color:#e8edf5;line-height:1.3">%s</div>'
         '<div style="font-family:ui-monospace,Menlo,monospace;font-size:14px;color:#8cc2ff;word-break:break-all;'
         'line-height:1.28;margin-top:1px">%s</div>' % (name, url))
    if note:
        s += '<div style="font-size:14px;color:#9fb0c4;line-height:1.28;margin-top:1px">%s</div>' % note
    return s + "</div>"
sA = panel(
    '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr 1.05fr;gap:20px;align-content:start">'
    '<div style="min-width:0"><div class="kk" style="color:#7ee787">原始碼</div>%s</div>'
    '<div style="min-width:0"><div class="kk" style="color:#f0c674">OpenAI 官方</div>%s</div>'
    '<div style="min-width:0"><div class="kk" style="color:#d2b3ff">Anthropic · Google</div>%s</div></div>'
    % (
        "".join(_entry(*r) for r in _col_code),
        "".join(_entry(*r) for r in _col_oai),
        "".join(_entry(*r) for r in _col_other),
    )
)

# ═══════════════════════════════════ APPENDIX B ═══════════════════════════════════
_term = [
    ("Policy πθ", "language model"),
    ("State / context c_t", "conversation · files · tool results · memory"),
    ("Action a_t", "text answer · read file · edit file · shell command"),
    ("Environment", "repo · filesystem · terminal · external services"),
    ("Observation o_t", "file content · stdout · stderr · exit code · diff"),
    ("Reward / verifier", "tests · CI · review · metric · user acceptance"),
    ("Episode / rollout", "一段長 agent turn 或一次任務 session"),
]
sB = panel(
    '<div style="flex:1;min-height:0;overflow:hidden"><table class="tb">'
    "<thead><tr><th style='width:44%%'>Model / RL language</th><th>Coding agent language</th></tr></thead><tbody>%s</tbody></table></div>"
    '<div class="strip" style="margin-top:14px;background:rgba(188,140,255,.10);border:1px solid rgba(188,140,255,.35);color:#d2b3ff">'
    "對照不是宣稱 agent 是完整 MDP：真實環境有外部副作用、使用者中途輸入與 non-Markov state。</div>"
    % "".join(
        "<tr><td style='color:#8cc2ff;font-family:ui-monospace,Menlo,monospace;font-size:17px'>%s</td>"
        "<td style='color:#c3cddb'>%s</td></tr>" % t
        for t in _term
    )
)

# ═══════════════════════════════════ APPENDIX C ═══════════════════════════════════
_risk = [
    ("#3fb950", "Low", "read-only search · local grep · inspect files", "automatic + log"),
    ("#58a6ff", "Medium", "code edit inside worktree · local test", "diff + test evidence"),
    ("#e3b341", "High", "delete files · modify config · network · install dependency", "permission + explicit scope"),
    ("#f85149", "Critical", "production · secrets · money · external data · irreversible", "separate authority + audit + rollback"),
]
sC = panel(
    '<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:11px;justify-content:center">%s</div>'
    '<div class="strip" style="margin-top:14px;background:rgba(63,185,80,.10);border:1px solid rgba(63,185,80,.35);color:#7ee787">'
    "讓人少看幾個確認視窗，但每次看的時候，手上要有證據。</div>"
    % "".join(
        '<div style="display:flex;align-items:center;gap:16px;border:1px solid %s55;background:%s12;border-radius:10px;padding:17px 18px">'
        '<div style="flex:0 0 108px;font-size:20px;font-weight:750;color:%s">%s</div>'
        '<div style="flex:1;font-size:18px;color:#c3cddb;line-height:1.4">%s</div>'
        '<div style="flex:0 0 300px;font-size:17px;color:%s;text-align:right;line-height:1.4">%s</div></div>' % (c, c, c, n, d, c, o)
        for c, n, d, o in _risk
    )
)


# ═══════════════════════════════════ SLIDE ASSEMBLY ═══════════════════════════════════
def S(sid, role, label, title, blocks, key, note, claim, budget, goal,
      binding=None, ev="reconstructed-diagram", must=True, appendix=False):
    d = {
        "id": sid, "pageRole": role, "title": title,
        "purpose": goal, "keyMessage": key, "speakerNote": note, "claim": claim,
        "evidenceType": ev, "evidenceSource": binding or "talk narrative",
        "mustIncludeVisual": must,
        "visualRequirement": "redraw-allowed" if must else "any-visual",
        "visualSourceType": "redraw" if must else "placeholder",
        "densityBudget": budget, "audienceGoal": goal,
        "contentBlocks": ([{"type": "label", "content": label}] if label else [])
        + ([{"type": "heading", "content": title}] if title and label is not None else [])
        + blocks,
    }
    if binding:
        d["visualBinding"] = binding
    if appendix:
        d["appendix"] = True
        d["section"] = "Appendix"
    return d


slides = [
    S("title", "hook", None, "從 Claude Code、Gemini CLI 與 Codex 認識 Harness", [s1],
      "模型輸出的只是 token；Harness 讓 token 變成 action。",
      "今天不是要比較三套工具誰比較強，也不是單純介紹 Claude Code、Gemini CLI 或 Codex 的功能。我的背景主要是訓練模型、打造模型、做長上下文和 post-training，所以我想從模型訓練者會問的問題開始：模型輸出一個 Tool Call 之後，這些 token 到底怎麼變成真實世界裡的程式碼修改？這中間的系統，就是今天要談的 Harness。整場會沿著右邊這條鏈子走：Token、Tool Call、Runtime、Evidence。",
      "Harness 是把模型輸出轉成真實行動的 inference-time environment wrapper。", 35,
      "聽眾知道這是一場從模型訓練者視角出發的原始碼導讀。",
      binding="Reconstructed diagram — token→evidence chain"),

    S("speaker-intro", "hook", None, "Eric Lam", [s1b],
      "今天的視角是訓練模型的人，不是 runtime 維護者。",
      "先花三十秒自我介紹。我是 Eric Lam，做人工智慧研究跟模型開發的博士生。平常做的是 pre-training、post-training、長上下文，還有教模型怎麼使用工具、收 tool-use 的 trajectory。也在 GitHub 上做一些開源，另外有一個叫 Open Formosa 的專案。（指底部）這一句我想先說清楚，因為它決定了今天整場的視角。我不是 Claude Code、Gemini CLI 或 Codex 這三套 runtime 的維護者。我是從訓練模型的角度來讀它們的原始碼。所以等一下你會聽到我一直用 policy、observation、rollout 這些詞，那是我熟悉的語言。",
      "講者是模型訓練者，不是 runtime 維護者。", 35,
      "聽眾知道講者的背景，以及整場的觀看角度。",
      binding="Speaker profile + links", must=False),

    S("model-builder-question", "motivation", "Motivation", "模型會寫程式，為什麼還需要 Harness？", [s2],
      "Tool-use policy 可以訓練進模型，但 tool execution 不存在於模型參數裡。",
      "我們可以透過 SFT 或 RL 教模型產生合法的 Tool Call，也可以教它看到測試失敗後重新規劃。但模型輸出 run_tests 這幾個字，測試並不會自己跑起來。真正去啟動 pytest、把 stdout、stderr 和 exit code 拿回來的，是模型外面的程式。Pre-training 建立能力，post-training 教模型怎麼使用能力，而 Harness 提供能力可以作用的環境。右邊三個問題的答案都不在模型參數裡，全部要從環境讀回來。",
      "模型參數存的是 policy，不是 environment。", 45,
      "聽眾理解 tool-use policy 與 tool execution 是兩件事。",
      binding="Reconstructed diagram — training-to-runtime pipeline"),

    S("policy-vs-world", "concept-naming", "Boundary", "Tool-use 是能力，Tool Execution 是環境", [s2a],
      "Post-training teaches the policy; Harness provides the world.",
      "把上一頁的三個問題攤開來講。左邊這八項，是可以透過 post-training 真的訓練進模型的：什麼時候該用工具、選哪個工具、參數怎麼給、tool result 怎麼讀、失敗了怎麼重新規劃、什麼時候該問人、什麼時候要跑測試、什麼時候該停。這些都是 policy。右邊這九項，不管你再怎麼訓練都不會進到權重裡：現在到底掛了哪些工具、工具怎麼被執行、repo 現在長什麼樣、stdout 和 exit code 是什麼、session 與 tool history、context 怎麼壓縮、permission 與 credential、真實測試與 logs、以及 checkpoint 與 rollback。這些是 world。右邊我用了四種顏色，等一下第 5 頁會看到它們正好對應 Harness 的四個能力層。一句話：Post-training teaches the policy; Harness provides the world。",
      "可訓練的是 policy，不可訓練的是 world。", 60,
      "聽眾能分辨哪些 agent 能力屬於模型、哪些屬於環境。",
      binding="Reconstructed diagram — learnable policy vs harness-provided world"),

    S("harness-definition", "concept-naming", "Definition", "Harness ＝ Agent Loop ＋ 四件模型做不到的事", [s2b],
      "System Prompt 是 Harness 的一部分，但 Harness 不等於 System Prompt。",
      "先把名詞定義好，後面讀原始碼才不會各說各話。OpenAI 自己的說法是：Codex 的 web、CLI、IDE、macOS app 都由同一個 harness 驅動，那就是 agent loop 與執行邏輯。把它拆開，至少有五個能力。Context Assembly 負責組裝這一輪要送進模型的東西。Agent Loop 負責反覆 model、tool、observation。Tool Runtime 負責驗證、排程、真的執行。Trust Boundary 是 permission、policy、sandbox、credential。State Management 是 session、memory、compaction、checkpoint、recovery。注意第一項和最後一項我用同一個紫色，因為它們其實是同一層的兩個時間尺度：一個是單輪組裝，一個是跨輪維持。右邊標的頁碼是等一下會讀到對應原始碼的地方。這頁最重要的一句話在最下面：System Prompt 只是 Context Assembly 裡的一層，等一下第 16 頁講 prompt 變薄的時候，我們會回來看這張圖。另外請先記住第四列 Trust Boundary，下一頁我要把它單獨拉出來講，因為它管的不只是模型。",
      "Harness 由五個能力組成，system prompt 只是其中一層。", 55,
      "聽眾拿到一個可以掛載後續所有內容的 Harness 定義。",
      binding="Reconstructed diagram — five harness capabilities (OpenAI Codex harness description)"),

    S("two-loops", "concept-naming", "Framework", "一個 Agent，需要兩個 Feedback Loop", [s4],
      "Harness 是雙向的：它約束模型的行動，也約束人類的委派與信任。",
      "上一頁那五列裡，Trust Boundary 是唯一一列同時管到模型跟人的。permission 限制模型能做什麼，approval 決定人要不要放行。我想把這一列拉開來看。很多人談 Harness 只談怎麼限制模型，但我想提出的是雙向 Harness。Agent Loop 是高頻率的：模型反覆提出 action，runtime 執行，環境回傳 observation。Human Loop 是低頻率、風險驅動的：人設定目標和範圍，看到證據後批准、修改方向、拒絕或驗收。兩個 loop 上面還要有 control plane：即使模型願意執行、使用者也想執行，沒有授權的 credentials、filesystem、network、budget 和 audit 邊界仍然不能被越過。這張圖是整場的骨架。接下來我不會只是宣稱它，我要用三份原始碼一條一條去驗：Agent Loop 在哪裡跑、人的批准在哪一行變成狀態轉移、control plane 又卡在什麼位置。下一頁先給你地圖。",
      "Agent loop 與 human loop 共用同一個 control plane。", 55,
      "聽眾記得 Harness 有兩個迴圈，而且人也在迴圈裡面。",
      binding="Reconstructed diagram — bidirectional harness"),

    S("source-reading-map", "roadmap", "Roadmap", "今天不讀整個 repo，只追一個 Tool Call", [s3],
      "用一條資料流串起三套系統：model output → tool request → policy → execution → observation。",
      "概念到這裡結束，剩下的時間我們讀程式碼。這是「帶你讀源碼」Track，但我們不會把三個 repo 從頭讀到尾。每套系統只回答一個問題，三個問題合起來，正好驗證上一頁那張雙向圖。Gemini CLI 讓我們看 model function call 如何變成 tool request。Codex 讓我們看一個 turn 如何包含多次 sampling 和 tool execution。Claude Code 的完整 core 沒有完整開源，所以我們讀官方 Agent SDK 的公開邊界，理解 SDK 如何控制 Claude Code CLI，而不是假裝讀到了不存在的 core runtime。附帶一提，Gemini CLI 在 2026 年 5 月宣布轉向 Antigravity CLI，個人方案 6 月 18 日停止服務，但企業與 API key 路線繼續，原始碼仍然是最好的閱讀材料。",
      "三套系統共用同一條 tool-call 資料流。", 50,
      "聽眾知道接下來要讀哪些檔案，以及每個檔案要回答什麼問題。",
      binding="Reconstructed diagram — source map and shared dataflow"),

    S("gemini-turn", "source-reading", "Source reading · Gemini CLI",
      "Gemini：Function Call 先變成 Runtime Event", [s5],
      "Turn.run() 不執行工具；它把模型輸出轉成 ToolCallRequest。",
      "這裡是 Gemini CLI 很漂亮的邊界。模型 API 回傳的是 response stream，裡面可能有文字，也可能有 functionCalls。注意 Turn.run() 對這兩者的處理是對稱的：文字 yield Content，function call 也只是 yield 一個 event。它的責任不是執行工具，而是把 function call 變成 runtime 可以理解的 ToolCallRequestInfo，補上 callId、name、args、display、traceId，推進 pendingToolCalls，然後 yield ToolCallRequest。從模型訓練角度看，這就是 token-level output 進入 action space 的第一步。這兩段節錄自 main branch 的 turn.ts，只刪掉與這條路徑無關的分支，並把括號收合成單行以放進投影片；函式名與事件型別都沒有改。",
      "模型 function call 在 Gemini CLI 只會被正規化成 runtime event。", 40,
      "聽眾看到 model output 與 tool execution 之間存在明確的程式碼邊界。",
      binding="Source excerpt — google-gemini/gemini-cli packages/core/src/core/turn.ts",
      ev="figure"),

    S("gemini-scheduler", "source-reading", "Source reading · Gemini CLI",
      "Gemini：為什麼 Tool Call 不能直接執行？", [s6],
      "Scheduler 把工具呼叫變成狀態機：Validating → Policy → Confirmation → Scheduled → Executing。",
      "模型說「我要執行 shell」不代表 runtime 就會照做。Scheduler 先跑 BeforeTool hook，再做 policy check。Policy 的三個結果是 allow、deny、ask_user。ask_user 會進入 confirmation；如果使用者 cancel，現在的 call 會被標成 cancelled，後續排程也會被取消。這裡有一個很值得注意的細節：在 non-interactive 模式下，ask_user 會被自動降級成 deny。沒有人可以批准的時候，系統選擇不做，而不是預設放行。這就是雙向 Harness 的第一個原始碼證據。你注意這條路徑：tool call 走到 Confirmation 就停住了，程式在那邊 await，等一個外部的回答。你不點同意，它永遠不會進到 Executing。所以人不是看完之後在旁邊給意見，你那一下點擊，就是讓這台狀態機往前走的那個輸入。這段是依原始碼結構重寫的簡化版，函式名與 policy 決策值都是真的。到這裡，一個 tool call 的一生我們追完了：模型吐出字串、變成請求、通過 policy、被批准、真的執行。但請注意一件事：剛才在 await 的是 scheduler，不是模型。模型早在吐完那串 token 的時候，那一次推論就結束了。它沒有辦法停在半路等你點同意、等 pytest 跑完。所以工具執行完之後，結果是在 harness 手上，模型完全不知道。那模型要怎麼知道？",
      "人的回答是 tool call 從 Confirmation 走到 Executing 的必要條件。", 45,
      "聽眾理解 permission 是狀態機的一部分，denial 也是一種 observation。",
      binding="Source excerpt — google-gemini/gemini-cli packages/core/src/scheduler/scheduler.ts",
      ev="figure"),

    S("codex-run-turn", "source-reading", "Source reading · OpenAI Codex",
      "Codex：一個 Turn 裡，模型被呼叫幾次？", [s7],
      "一個 user turn 可能包含多次 sampling、tool execution 與 observation update。",
      "答案只有一個：再呼叫模型一次，把 tool result 放進新的 context。模型是一個 stateless 的函式，context 進去、token 出來，中間不能暫停。所以每多一個 tool result，就必須多一次推論。工具跑幾次，模型就被呼叫幾次。這就是 Codex run_turn() 裡那個 loop 存在的理由。一次 user turn 不等於一次 model forward。模型根據目前 context 產生下一個 action；如果 action 是 tool call，runtime 執行後把結果加回 conversation，再跑下一次 sampling；只有當模型只回 assistant message，turn 才結束。needs_follow_up 就是這個 loop 要不要繼續的條件。到這裡我想給這段來回一個名字：rollout。如果你沒接觸過 RL，rollout 就是讓一個決策者在環境裡一直走、走到結束為止的那一整段軌跡。我們平常訓練 tool-use 模型時收的資料，收的就是這種東西。另外補一點：工具執行本身也不在模型裡，Codex 有獨立的 ToolCallRuntime，持有 session、step context、tracker 和 parallel execution lock，負責平行或序列化、處理 cancellation 與 failure。如果你修過 RL，這三個式子你已經很熟；沒修過也沒關係，白話就是：模型看目前手上的東西決定下一步，harness 去做，做完的結果再加回去給模型看。我不會說 coding agent 就是一個乾淨的 MDP，因為真實環境有外部副作用、使用者會中途插話、狀態也不是全都看得到。但用 rollout 來理解這段迴圈非常自然。",
      "一個 turn 是一段 rollout，不是一次 forward。", 45,
      "聽眾能用 rollout 的語言重新描述 agent loop。",
      binding="Source excerpt — openai/codex codex-rs/core/src/session/turn.rs",
      ev="figure"),

    S("codex-compaction", "source-reading", "Source reading · OpenAI Codex",
      "Codex：Long Context 仍然需要 Harness 管理", [s8],
      "Context window 給的是容量；要不要壓、什麼時候壓，是 harness 決定的。",
      "這一頁跟長上下文最有關係。很多人的直覺是：只要模型支援 256K、512K 甚至 1M，agent 就不用管記憶了。但程式碼顯示 run_turn() 會一直檢查 token status，如果還需要 follow up 而 token limit 到了，就跑 run_auto_compact，然後 continue。注意最後那個 continue：壓縮完不是重來，是同一段 rollout 在新視窗裡接下去。那壓縮到底做了什麼？OpenAI 的 compaction 官方文件講得很清楚，三個答案就在下面。留下什麼：使用者訊息、最近的項目，加上一個 compaction item。丟掉什麼：官方甚至直接建議你可以把最近一個 compaction item 之前的東西整批丟掉，也就是舊的 assistant 回覆、tool result、之前讀過的檔案內容。怎麼接下去：帶著這個新視窗回到同一個 loop。（指最下面那行）這裡有一件事我覺得特別值得講。那個 compaction item 是加密的，文件的原話是 opaque and not intended to be human-interpretable，而且由伺服器產生。換句話說，你的 agent 把什麼記下來、忘了什麼，你自己讀不到。這件事下一頁會再出現一次。",
      "長 context 不等於不用管理 context。", 45,
      "聽眾理解 context compaction 是 long-horizon state management。",
      binding="Source excerpt — openai/codex codex-rs/core/src/session/turn.rs (auto compaction path)",
      ev="figure"),

    S("compaction-detail", "source-reading", "Source reading · OpenAI Codex",
      "Compaction 留下什麼、丟掉什麼、怎麼接下去", [s8b],
      "壓縮後的新視窗＝使用者訊息＋最近項目＋一個加密摘要。",
      "上一頁最後那個 continue，帶著一個新視窗回到 loop。這一頁把新視窗打開來看。（指兩條長條）上面是壓縮前：指令、tool results、中間狀態，最後溢出。下面是壓縮後，剩下大約這麼一小條。三個問題我一個一個回答，依據是 OpenAI 的 compaction 官方文件。留下什麼：使用者訊息、最近的幾個項目，加上一個 compaction item，那就是壓縮出來的摘要。丟掉什麼：舊的 assistant 回覆、之前的 tool result、早先讀進來的檔案內容。官方文件甚至有一條 latency tip，直接建議你把最近一個 compaction item 之前的東西整批丟掉，因為那個 item 已經帶著繼續下去所需要的 context。怎麼接下去：新視窗就是摘要加上保留的項目，回到 run_turn() 的 continue，同一段 rollout 沒有中斷。（指最下面，放慢）這裡有一件事我覺得特別值得講。那個 compaction item 是加密的。官方文件的原話是 opaque and not intended to be human-interpretable，而且 server-side compaction 由伺服器產生。換句話說，你的 agent 把什麼記下來、忘了什麼，你自己讀不到。這件事下一頁會再出現一次，而且更明顯。",
      "壓縮的保留與丟棄規則來自 OpenAI 官方文件，摘要本身不可讀。", 60,
      "聽眾知道 compaction 具體留下什麼、丟掉什麼，以及摘要不可讀。",
      binding="OpenAI compaction guide + reconstructed before/after diagram"),

    S("claude-sdk-boundary", "source-reading", "Source reading · Claude Agent SDK",
      "Claude：這一輪送進模型的東西，是誰組的？", [s9],
      "Context Assembly 是一疊層，SDK 給你的參數就是每一層的掛點。",
      "前面兩套系統各自處理了兩個能力：Gemini 讓我們看 Tool Runtime 跟 Trust Boundary，Codex 讓我們看 Agent Loop 跟 State Management。五個裡面還剩一個沒講，就是 Context Assembly。這一站交給 Claude，因為它是這一層堆得最厚的。（指程式碼）Claude Agent SDK 的 Query 參數本身就是一張清單：system_prompt 決定要不要用內建的、要不要加自己的；setting_sources 決定專案、使用者、本機設定要不要讀進來；agents 跟 skills 是子代理與按需載入的能力；hooks 讓你在送出前再改一次。這些全部都是 Context Assembly 的掛點。（指層次圖，由上往下帶）真正送進模型的那一輪，至少疊了這幾層。最上面是 base system prompt，harness 內建，你通常看不到。再來是 CLAUDE.md 跟專案指令，每一輪都送。Skills 是用到才載入，也就是 progressive disclosure。Memory 跟 References 是跨 session 帶過來的。工具描述本身也佔 token。最下面是對話歷史加 tool results，跑愈久這塊愈大。（指底部，放慢）重點是最後這句：這幾層會互相重複，甚至互相衝突。同一件事 system prompt 講一次、CLAUDE.md 又講一次、skill 裡再講一次，模型要自己決定聽誰的。第 16 頁我們會看到 Anthropic 怎麼處理這個問題，那個 80% 砍掉的，就是最上面那一層。",

      "Context Assembly 有很多層，而且會互相衝突。", 50,
      "聽眾理解公開邊界本身就是架構資訊。",
      binding="Source excerpt — anthropics/claude-agent-sdk-python query.py, _internal/client.py, transport/subprocess_cli.py",
      ev="figure"),

    S("harness-compare", "synthesis", "Synthesis", "三套 CLI，同樣五個能力，不同的切線", [s9b],
      "五個能力三家都有；差別是哪一段被搬到伺服器上。",
      "三套讀完了，我們把它們並排看一次。左邊那一欄我除了寫能力名稱，還加了一行白話的問句，因為這五個詞是第 5 頁定義的，隔了九頁大家可能忘了。（指第一列）原始碼公開到哪，也就是你讀得到多少。Gemini 跟 Codex 的核心全公開，Claude 只有 SDK 公開，CLI 是打包好的。這一列決定了後面每一列你能看多深。（指第二列）Context Assembly，這一輪送什麼給模型。Gemini 的組裝邏輯就在 core 裡，你讀得到它怎麼組；Codex 把專案規則放在 AGENTS.md；Claude 分成四層，而且會互相衝突。（指第三列，這一列值得多講兩句）Agent Loop，誰決定要不要再跑一輪。這兩家的差別很有意思。Gemini 的 Turn 只負責吐事件，它自己不迴圈，要不要再跑一輪是外層決定的。Codex 相反，迴圈就寫在 run_turn 這個函式裡面，needs_follow_up 一路控制到底。同樣一件事，一個把控制權放外面，一個包在裡面。Claude 這一層我們看不到。（指第四列）Tool Runtime，工具實際在哪裡執行。Gemini 是 scheduler 排程，跟主程式同一個行程；Codex 可以平行也可以取消；Claude 是交給另一個行程，也就是 claude CLI。（指第五列）Trust Boundary，誰決定這件事能不能做。Gemini 是允許、拒絕、問人三個值，全部在本機；Codex 是本機規則加 auto-review；Claude 是本機 hook 加上伺服器端的分類器。（指第六列）State Management，跑很久之後記憶怎麼辦。Gemini 太長就壓縮；Codex 自動壓縮而且摘要是加密的；Claude 可以 resume 舊 session。（指底部，放慢）我想留下的觀察在最下面。五個能力三家都有，沒有誰少一塊。真正的差別是切線的位置：哪一段被搬到伺服器上，你就讀不到，也改不了。Gemini 幾乎全部在你的機器上，所以最適合拿來讀原始碼。Codex 把記憶的摘要搬上去。Claude 把最後那道安全判斷搬上去。這不是誰好誰壞，是三種不同的取捨。",
      "三套系統的差別在於哪一段離開了你的機器。", 55,
      "聽眾能用同一組能力名稱比較三套系統，並看出切線位置的差異。",
      binding="Reconstructed comparison table across three harnesses", ev="table"),

    S("human-harness", "misconception-breaker", "Misconception",
      "人也需要 Harness：不要把流暢回答當證據", [s10],
      "Human instruction 不是自動合法授權；Agent self-report 也不是完成證據。",
      "語言模型最危險的地方之一，是它可以用非常流暢、有信心的語氣，描述一件沒有被完整驗證的事。而下面這三個數字說明，人類這一端的 harness 目前是失效的。第一，Anthropic 說使用者批准了 97% 的 permission prompt，但同一批人對完整 plan 的拒絕率是 39%，對單一 permission 只有 3%。人不是不會判斷，是被問到麻木。第二，在 1,053 名付費測試者的對照實驗裡，中途把一個 prompt 換成明顯危險的指令，人只攔下 13.6%，分類器攔下 89%；而且人在一個 session 裡看過 50 次提示之後，攔截率會從約 17% 掉到約 5%，分類器則維持水平。第三，62% 的使用者用過 bypassPermissions 或按過「不要再問」，25% 的互動 session 一開始就在 bypass 模式。人不只是漏看，是主動把自己的 harness 拆掉。這些是 Anthropic 自家的研究，不能直接推論到所有環境，而且他們自己也說 production 變更仍應由人審查。但有一個設計細節值得注意：那個分類器刻意看不到 Claude 的說明文字和 tool result，只看使用者說了什麼、agent 實際下了什麼指令。理由是不要讓 agent 用漂亮的說法說服審查者。這正好是我今天要講的那句話，只是他們把它寫進了系統：Human instruction 不是自動合法授權；Agent self-report 也不是完成證據。所以答案不是叫人看更多確認視窗，附錄 C 有一份 risk-based 的分級表。",
      "人的信任行為也需要被約束，而且現有的逐次確認已被證明無效。", 70,
      "聽眾建立以證據為單位、而非以語氣為單位的驗收習慣。",
      binding="Reconstructed diagram — blind trust vs evidence package"),

    S("prompt-thinner", "trend", "2026 Trend", ">80% 砍掉的，到底是哪一種東西？", [s11],
      "砍掉的全是寫給模型看的字；另外四個能力是程式碼，刪不掉。",
      "這一頁我要回答兩個問題：砍掉的到底是哪一種東西，還有為什麼 harness 沒事。（指左欄標題與小字）先講事實。Anthropic 在 2026 年 7 月說，對 Claude Opus 5、Claude Fable 5 這類比較新的模型，Claude Code 移除了超過 80% 的 base system prompt，而且在他們自己的 coding evaluations 上沒有測到可量化的退步。（指左欄四項，一項一項唸灰字那行）砍掉的是哪一種？我把每一種的長相寫在灰字那行，你們看過就知道我在說什麼。第一種，硬規則，長這樣：IMPORTANT: 改檔案前一定要先讀過。這種一條一條的命令，現在交給模型自己判斷。第二種，工具教學，長這樣：用 Bash 前先 cd 到專案根目錄，例如。這種改成把 tool description 本身寫清楚。第三種，一次講完，長這樣：Code review 流程，第一步看 diff、第二步看測試。開場就把整套流程寫完，現在改成需要時才載入，也就是 Skill。第四種，重複叮嚀。同一條規則 system prompt 寫過，CLAUDE.md 又寫了一次，只留一份。這四種有一個共同點：全部都是寫給模型看的字，而且全部屬於 Context Assembly 這一層，也就是第 13 頁那疊的最上面幾層。（指左欄下面的小字）兩個提醒。灰字那幾行是類型示意，不是 Claude Code 的原文。另外這也不是 80% 的 context 消失，不是 tools 或 runtime 消失。（指右欄，放慢）那為什麼 harness 沒事？你看右邊這四項，全部都是我們這場親手讀過的原始碼。Agent Loop 是 run_turn 裡那個 loop，第 10 頁。Tool Runtime 是 Validating 到 Policy 到 Executing 那台狀態機，第 9 頁。Trust Boundary 是 policy 三個值加上伺服器分類器，第 9 頁跟第 14 頁。State Management 是 run_auto_compact，第 11 頁。這四段沒有一段是文字。它們是程式碼。（指底部，放慢）所以答案很簡單：你可以刪掉一段字，你刪不掉一個 loop。順帶提一下另一個方向。Dynamic Workflows 讓 Claude 可以自己寫一份 JavaScript workflow，開 subagents、做 fan-out 跟驗證。但那份 workflow 仍然跑在 base harness 上，它不能自己創造 credential、不能解除 sandbox、不能給自己原本沒有的權限。",
      "被砍的是規則文字，不是 harness 的程式碼。", 55,
      "聽眾能正確解讀 80% 這個數字的範圍。",
      binding="Reconstructed diagram — layered responsibility shift"),

    S("training-implications", "implication", "Back to training",
      "對模型訓練的啟示：不要只收成功 Tool Call", [s12],
      "下一代 Agent Model 要學的是完整 rollout：失敗、拒絕、重試、驗證與停止。",
      "這是我覺得最值得帶回模型訓練的一點。很多 tool-use dataset 只保留乾淨成功路徑，讓模型學會模仿理想 tool call。但真實 harness 裡會有 tool not found、invalid params、permission denied、test failed、user steering、context compaction、timeout、cancelled。這些都不是雜訊，而是 agent policy 應該學會處理的 observation。特別是 permission denial：它是環境給的合法回饋，模型該學的是換一條路或停下來問，而不是重試繞過。Agent 評測也不能只看最後回答漂不漂亮，而要看整段 rollout 是否真的完成任務、是否產生副作用、成本是否合理、失敗時能否恢復。",
      "Agent 訓練資料應該涵蓋失敗與拒絕。", 55,
      "聽眾知道 trajectory 資料與評測要涵蓋哪些狀態。",
      binding="Reconstructed diagram — bad dataset vs full trajectory"),

    S("closing", "close", None, "Prompt 可以變薄，責任不能變薄", [s13],
      "模型決定下一步做什麼；Harness 決定那一步能不能做、看不看得到、救不救得回來。",
      "讀完這幾段原始碼，我想留下的不是某個產品功能，而是一條能力邊界。模型變強後，我們確實應該刪掉為舊模型留下的過度 prompt patch；我們也可以讓模型動態產生 workflow。但工具執行、狀態、證據、權限、復原和責任歸屬，不能因為模型更會說話就消失。模型負責產生下一步；Harness 負責讓下一步可執行、可觀察、可限制、可驗證、可恢復。Delegation is not abdication。委派工作，不等於委派責任。謝謝大家，我們留三到四分鐘 Q&A。",
      "模型管下一步，harness 管能不能做、看不看得到、救不救得回來。", 45,
      "聽眾帶走一句可以複述的結論。",
      must=False),

    S("sources", "appendix", "Appendix A", "Sources and reading anchors", [sA],
      "所有關鍵主張都對應到官方文件、部落格或原始碼檔案。",
      "這頁留給問問題的人。三份原始碼是主要閱讀材料；四篇官方文章提供 agent loop、app server、harness engineering 與 context engineering 的一手說法。Gemini CLI 的轉換公告日期是 2026 年 5 月 19 日，個人方案在 6 月 18 日停止服務，企業與 API key 路線繼續。",
      "每個主張都可以追溯來源。", 60, "聽眾可以自行查證與延伸閱讀。",
      binding="Source table", ev="table", appendix=True),

    S("terminology", "appendix", "Appendix B", "Terminology：RL 語言 ↔ Agent Runtime 語言", [sB],
      "RL 語言與 coding agent 語言的對照表。",
      "如果你是做 RL 或 post-training 的人，這張表可以幫你把 agent runtime 的名詞翻譯回熟悉的語言。但要注意最下面那行提醒：這是對照，不是宣稱 agent 環境就是一個乾淨的 MDP。",
      "兩套語言可以互相翻譯。", 45, "聽眾能在兩套術語之間切換。",
      binding="Terminology mapping table", ev="table", appendix=True),

    S("risk-human-harness", "appendix", "Appendix C", "Risk-based Human Harness", [sC],
      "人類監督應該依風險分級，而不是依提示次數分級。",
      "Human Harness 的目標不是讓人看更多確認視窗，而是讓人只在值得看的地方出現，且一出現就能看到足夠證據。低風險動作自動執行但留下 log；中風險看 diff 與測試證據；高風險要明確權限與範圍；critical 等級要有獨立授權、audit 與 rollback plan。",
      "監督強度應與風險等級對齊。", 60, "聽眾拿到一份可以直接套用的分級表。",
      binding="Risk ladder diagram", appendix=True),
]

with open("slide_data.json", "w", encoding="utf-8") as f:
    json.dump({"slideData": slides, "themePreset": "dark-terminal", "venuePreset": "iclr"},
              f, ensure_ascii=False, indent=1)
print("slides:", len(slides))
