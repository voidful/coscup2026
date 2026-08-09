import sys, re
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
DARK = ('  "dark-terminal":{bg:"#05070b",frame:"#0b0f16",text:"#e8edf5",muted:"#9fb0c4",'
        'border:"#232c3b",accent:"#58a6ff",positive:"#3fb950",negative:"#f85149",'
        'neutral:"#8b949e",panel:"#0f151e"},\n')
anchor = 'const themeTokens={\n'
assert anchor in s, "themeTokens anchor missing"
if '"dark-terminal":{bg' not in s:
    s = s.replace(anchor, anchor + DARK, 1)
# dark-appropriate surfaces for template-owned components (token-driven, no layout change)
OV = (
 '<style id="dark-surface">'
 # ── deck surfaces: template components assume a light frame ──
 'body[data-dark] .evidence-frame,body[data-dark] .metric-card,body[data-dark] .card{background:rgba(255,255,255,.03)}'
 'body[data-dark] .evidence-frame figcaption,body[data-dark] .visual-caption{background:rgba(255,255,255,.02)}'
 'body[data-dark] .placeholder{background:rgba(255,255,255,.02)}'
 'body[data-dark] .controls{background:rgba(20,26,36,.92);color:#c9d4e2}'
 'body[data-dark] .result-table th{color:#e8edf5}'
 # ── edit mode fix 1: give the editing canvas a real height.
 #    #edit-slide-root is a plain block with auto height, so .slide{height:100%}
 #    collapses and any flex-filling contentBlocks slide renders at 0px.
 'body[data-dark].edit-mode #edit-slide-root{height:675px;display:flex;flex-direction:column}'
 'body[data-dark].edit-mode #edit-slide-root>.slide{flex:1 1 auto;min-height:0}'
 # ── edit mode fix 2: editor chrome has hardcoded white backgrounds but reads
 #    colour from --text/--muted/--border. Re-declare light tokens on the chrome
 #    subtrees so every descendant (including dynamically built rows) inherits them.
 'body[data-dark].edit-mode .editor-toolbar,body[data-dark].edit-mode .editor-sidebar,'
 'body[data-dark].edit-mode .editor-inspector,body[data-dark].edit-mode .theme-panel'
 '{--text:#1a1a2e;--muted:#4a4a6a;--border:#e2e8f0;--panel:#fafafa;--frame:#fff;color:#1a1a2e}'
 '</style>')
if 'id="dark-surface"' not in s:
    s = s.replace('</head>', OV + '</head>', 1)
if 'data-dark' not in s.split('<body')[1][:200]:
    s = re.sub(r'<body([ >])', r'<body data-dark\1', s, count=1)
open(p, 'w', encoding='utf-8').write(s)
print("theme patched")
