# 從 Claude Code、Gemini CLI 與 Codex 認識 Harness

> 一個 Tool Call、兩個迴圈：模型如何行動，人如何保持控制

COSCUP 2026「帶你讀源碼」Track 的講稿與投影片。

**講者**：Eric Lam（[@voidful](https://github.com/voidful)）
**長度**：30 分鐘（主講 26:30 ＋ Q&A 3:30）
**投影片**：18 張主講 ＋ 3 張附錄

---

[簡報網頁原始檔](index.html)

## 看投影片

直接開 [`index.html`](index.html)，不需要任何伺服器或建置步驟。整份是單一自足的 HTML，圖表與樣式全部內嵌。

| 按鍵 | 功能 |
|---|---|
| `←` `→` | 換頁 |
| `F` | 全螢幕 |
| `E` | 編輯模式（可直接改字） |
| 數字鍵 | 跳頁 |
| `G` | 總覽 |

投影片是固定 1200×675 的舞台，視窗大小只改變 `transform: scale()`，排版不會重排。窗型模式排練過的樣子，全螢幕會一模一樣。

## 講稿

[`SCRIPT.md`](SCRIPT.md) 是逐字稿，不是大綱。包含：

- 時間配置表（每頁起訖時間）
- 18 頁逐字稿，附「畫面」提示、動作提示（指哪裡、何時停頓）、轉場句
- 9 題 Q&A 備答
- 現場提醒：必講三句、時間不夠可砍哪幾頁、絕對不能砍哪幾頁

---

## 這場在講什麼

模型輸出的只是 token。這串 token 怎麼變成真的打開檔案、執行測試、拿到 exit code？中間那一層系統就是 Harness。

整場沿著一個 tool call 走，讀三份原始碼：

| 系統 | 讀的檔案 | 回答的問題 |
|---|---|---|
| Gemini CLI | `core/turn.ts`、`scheduler/scheduler.ts` | Function call 在哪一行變成 tool request？為什麼不能直接執行？ |
| OpenAI Codex | `session/turn.rs` | 一個 turn 裡模型被呼叫幾次？context 滿了怎麼辦？ |
| Claude Agent SDK | `query.py`、`_internal/client.py`、`transport/subprocess_cli.py` | 這一輪送進模型的 context 是誰組的？ |

Harness 拆成五個能力：Context Assembly、Agent Loop、Tool Runtime、Trust Boundary、State Management。三套系統各自負責展示其中幾個，最後有一頁橫向比較。

核心論點：

1. Tool-use policy 訓練得進模型，tool execution 不在權重裡。
2. Harness 是雙向的：它約束模型，也約束人的授權與驗收。
3. System prompt 變薄，砍掉的是「寫給模型看的字」；另外四個能力是程式碼，刪不掉。
4. Prompt 可以變薄，責任不能變薄。

---

## 原始碼引用的誠實標註

投影片上每一段程式碼都有標籤：

| 標籤 | 意思 |
|---|---|
| 綠色 `EXCERPT · MAIN BRANCH` | 從 repo 的 main branch 直接節錄，只刪掉與該路徑無關的分支、把括號收合成單行放進投影片。函式名與型別未改。 |
| 琥珀 `SIMPLIFIED · 依原始碼結構重寫` | 依原始碼結構重寫的簡化版。函式名、變數名、決策值都是真的，但排版與細節有簡化。 |

第 16 頁左欄那四行灰色等寬字是**類型示意，不是 Claude Code 的原文**。

所有數據引用都標了來源與限制。例如 Anthropic 的 auto mode 研究是他們自家的研究，官方也建議 production 變更仍由人審查；投影片與講稿都有寫。

完整來源清單在投影片附錄 A。

---

## 重建投影片

投影片不是手寫 HTML，是由 slide data 注入 [Slider](https://github.com/voidful/Slider) 的 canonical template 產生的。

```bash
# 1. 產生 slide data
python3 build/build_slides.py

# 2. 用 Slider 的 renderer 注入 template
python3 <slider>/scripts/render_slideshow_artifact.py \
    --slide-data slide_data.json --mode html \
    --theme dark-terminal \
    --title "從 Claude Code、Gemini CLI 與 Codex 認識 Harness" \
    --output index.html

# 3. 套用暗色主題（在 themeTokens 加一組 dark-terminal，並修正編輯模式的樣式）
python3 build/patch_theme.py index.html
```

`build/build_slides.py` 是唯一的內容來源，所有文字、圖表、程式碼節錄、speaker note 都在裡面。

### 版位稽核

```bash
python3 build/tools/audit.py index.html shots   # 逐頁量溢出、截字、字級、截圖
python3 build/tools/clip.py index.html          # 字級加壓測試
```

`audit.py` 會檢查每一頁的垂直／水平溢出、被 `overflow:hidden` 容器裁掉的內容、小於 14px 的文字、破圖，並輸出每頁截圖。

`clip.py` 會把字級放大 5%、10%、15% 再測一次，用來模擬不同作業系統的字體度量差異。目前 21 頁在 +15% 加壓下仍然零裁切。

兩支都需要 Chromium（透過 Playwright）。

---

## 授權

投影片與講稿內容以 CC BY 4.0 釋出。

引用的原始碼片段版權屬各專案所有：
[google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)（Apache-2.0）、
[openai/codex](https://github.com/openai/codex)、
[anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python)。
