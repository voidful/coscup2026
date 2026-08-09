# 從 Claude Code、Gemini CLI 與 Codex 認識 Harness
## 完整講稿（30 分鐘）

**Track**：帶你讀源碼
**投影片**：18 張主講 + 3 張附錄
**配置**：主講 26:30，Q&A 3:30

> **語速校準**：本稿口說中文約 4,160 字。讀源碼的場合會有停頓跟指螢幕，實際語速大約每分鐘 150 到 170 字，換算 24.5 到 27.8 分鐘。第一次順稿請計時，太快就把第 7、8 頁的逐行帶讀放慢，太慢就砍「現場提醒」列的三頁。

---

## 時間配置表

| 時間 | 頁 | 標題 | 一句話 |
|---:|---:|---|---|
| 0:00–0:30 | 1 | 從 Claude Code、Gemini CLI 與 Codex 認識 Harness | 開場，立問題 |
| 0:30–1:00 | 2 | Eric Lam | 自我介紹，定調視角 |
| 1:00–2:10 | 3 | 模型會寫程式，為什麼還需要 Harness？ | 三個模型答不出來的問題 |
| 2:10–3:20 | 4 | Tool-use 是能力，Tool Execution 是環境 | 哪些學得會、哪些學不會 |
| 3:20–5:00 | 5 | Harness ＝ Agent Loop ＋ 四件模型做不到的事 | 定義 |
| 5:00–6:40 | 6 | 一個 Agent，需要兩個 Feedback Loop | 雙向 Harness |
| 6:40–7:45 | 7 | 今天不讀整個 repo，只追一個 Tool Call | 閱讀地圖 |
| 7:45–9:55 | 8 | Gemini：Function Call 先變成 Runtime Event | 邊界在哪一行 |
| 9:55–12:25 | 9 | Gemini：為什麼 Tool Call 不能直接執行？ | 人不點，流程就不動 |
| 12:25–14:35 | 10 | Codex：一個 Turn 裡，模型被呼叫幾次？ | 一次 Enter，多次推論 |
| 14:35–15:40 | 11 | Codex：Long Context 仍然需要 Harness 管理 | 壓縮完不是重來 |
| 15:40–16:50 | 12 | Compaction 留下什麼、丟掉什麼、怎麼接下去 | 摘要是加密的，你讀不到 |
| 16:50–18:05 | 13 | Claude：這一輪送進模型的東西，是誰組的？ | Context Assembly 有很多層 |
| 18:05–19:05 | 14 | 三套 CLI，同樣五個能力，不同的切線 | 差別在哪一段搬到伺服器 |
| 19:05–21:40 | 15 | 人也需要 Harness：不要把流暢回答當證據 | 三個數字 |
| 21:40–23:30 | 16 | >80% 砍掉的，到底是哪一種東西？ | 砍掉字，砍不掉程式碼 |
| 23:30–25:20 | 17 | 對模型訓練的啟示：不要只收成功 Tool Call | 回到訓練 |
| 25:20–26:30 | 18 | Prompt 可以變薄，責任不能變薄 | 三句回顧 ＋ 收尾 |
| 26:30–30:00 | — | Q&A | — |

---

# 第 1 頁｜開場（0:00–0:30）

**畫面**：標題、副標、底下一行終端機指令、右側 Token → Tool Call → Runtime → Evidence

大家好。

今天這場不會是三套工具的功能比較。我想從一個訓練模型的人會問的問題開始。

（指螢幕下方）當我們對 Claude Code 或 Codex 說「幫我找出這個 bug、修好它，然後執行測試」，模型最後產生的東西還是 token，還是一串字。那這串字是怎麼變成真的打開檔案、真的改程式碼、真的跑起測試的？

中間那一層系統，就是今天要講的 Harness。

（指右側）整場我們會沿著這條鏈子走：Token、Tool Call、Runtime、Evidence。四站，走完就結束。

**轉場**：在進正題之前，先花三十秒讓大家知道我是誰。

---

# 第 2 頁｜Eric Lam（0:30–1:00）

**畫面**：左側姓名與三行背景、右側兩張連結卡、底部藍色定調條

先花三十秒自我介紹。

我是 Eric Lam，做人工智慧研究跟模型開發的博士生。

平常做的是 pre-training、post-training、長上下文，還有教模型怎麼使用工具、收 tool-use 的 trajectory。

（指右上）也在 GitHub 上做一些開源，帳號是 voidful。

（指右下）另外有一個叫 Open Formosa 的專案，在 openformosa.com。

（指底部，放慢）

這一句我想先說清楚，因為它決定了今天整場的視角。

我不是 Claude Code、Gemini CLI 或 Codex 這三套 runtime 的維護者。我是從**訓練模型的角度**來讀它們的原始碼。

所以等一下你會聽到我一直用 policy、observation、rollout 這些詞。那是我熟悉的語言。

**轉場**：好，我們先看，為什麼光有模型參數不夠。

---

# 第 3 頁｜模型會寫程式，為什麼還需要 Harness？（1:00–2:10）

**畫面**：左邊三層訓練管線，右邊三個問題

先講我熟悉的部分。

（指左）Pre-training 讓模型學會語言、知識、程式碼，還有一般的推理。Post-training 再教它遵循指令、產生合法的 tool call、看懂 tool result，失敗了會重新規劃。

到這裡為止，模型確實已經會「寫程式」了。

但是。

（指右）你看右邊這三題。第一，模型怎麼知道你的 repo 現在有哪些檔案？第二，模型怎麼真的跑 pytest，拿到 exit code？第三，模型怎麼知道自己改對了？

這三題的答案，都不在權重裡面。

模型輸出 `run_tests` 這幾個字，測試不會自己跑起來。真正去啟動 pytest、把 stdout、stderr 和 exit code 拿回來的，是模型外面的程式。

（停一拍）

所以我會這樣分：pre-training 建立能力，post-training 教模型怎麼用能力，Harness 提供能力可以作用的環境。

**轉場**：這條線可以畫得更清楚一點。

---

# 第 4 頁｜Tool-use 是能力，Tool Execution 是環境（2:10–3:20）

**畫面**：左八項（藍點）、右九項（四色點）、底下英文核心句

我把上一頁那三題攤開來講。

（指左）左邊這八項，是可以透過 post-training 真的訓練進模型的。什麼時候該用工具、選哪個工具、參數怎麼給、tool result 怎麼讀、失敗了怎麼重新規劃、什麼時候該問人、什麼時候要跑測試、什麼時候該停下來。

這些都是判斷，都是 policy。你給對資料、設計對 reward，模型是學得起來的。

（指右）右邊這九項，你再怎麼訓練都不會進到權重裡。

現在到底掛了哪些工具、工具怎麼被執行、repo 現在長什麼樣、stdout 和 exit code 是什麼、session 跟 tool history、context 怎麼壓縮、permission 跟 credential、真實的測試跟 log、還有 checkpoint 跟 rollback。

這些不是能力，是環境。

（指右側顏色）右邊我用了四種顏色，等一下下一頁你會看到，它們正好對應 Harness 的四個能力層。

（指底部）一句話：Post-training teaches the policy; Harness provides the world.

**轉場**：那 Harness 到底是什麼？我們把名詞先定義好。

---

# 第 5 頁｜Harness ＝ Agent Loop ＋ 四件模型做不到的事（3:20–5:00）

**畫面**：上方 OpenAI 定義、中間五列能力、底部綠色結論條

先講 OpenAI 自己的說法。

（指上方）他們把 Codex Harness 描述成「貫穿所有 Codex 介面的 agent loop 與執行邏輯」。web、CLI、IDE、macOS app，背後是同一套 harness。

把它拆開，至少有五個能力。

**Context Assembly**。負責組裝這一輪要送進模型的東西：system prompt、專案指令、檔案內容、對話歷史、工具描述。

**Agent Loop**。反覆進行 model、tool、observation、model。

**Tool Runtime**。驗證、排程，然後真的去執行 file、Shell、MCP 這些工具。

**Trust Boundary**。permission、approval、policy、sandbox、credential。

**State Management**。session、memory、compaction、checkpoint、recovery。

（指顏色）注意第一項跟最後一項我用同一個紫色。這不是配色偷懶。它們其實是同一層的兩個時間尺度：一個是單輪要組什麼進去，一個是跨輪要留什麼下來。

（指右側頁碼）右邊那些頁碼，是等一下會讀到對應原始碼的地方。這頁同時是一張地圖。

（指底部，放慢）這頁最重要的一句話在最下面：System Prompt 只是 Context Assembly 的一層。Prompt 變薄，另外四項不會消失。

第 16 頁我們會回來看這張圖。

（指第四列）另外請先記住 Trust Boundary 這一列。permission、approval、policy、sandbox、credential。下一頁我要把它單獨拉出來講。

**轉場**：因為這五列裡面，只有這一列同時管到模型跟人。

---

# 第 6 頁｜一個 Agent，需要兩個 Feedback Loop（5:00–6:40）

**畫面**：左 Agent Loop、右 Human Loop、底下紫色 Control Plane

上一頁那五列裡面，Trust Boundary 是唯一一列同時管到兩邊的。permission 限制模型能做什麼，approval 決定人要不要放行。

我想把這一列拉開來看。

（指左）大部分人談 harness，只談左邊這個。

Agent Loop。模型根據 context 產生 action，runtime 執行，環境回傳 observation，模型再決定下一步。這個迴圈跑得很快，可能幾秒一次。

但我想提出的是「雙向 Harness」。

（指右）右邊還有一個 Human Loop。人不應該只在一開始打一段 prompt，然後在最後看到一句「完成了」就按 merge。人要定義目標、限定範圍、看到證據之後決定批准、修正方向、拒絕，或者驗收。

這個迴圈跑得慢，而且是風險驅動的。

兩個迴圈頻率差很多。Agent Loop 幾秒一次，Human Loop 不可能幾秒一次。所以好的設計不是每個 `ls`、每個 `grep` 都跳確認視窗，而是把低風險、可逆的操作留給 agent，把人的注意力留給不可逆、跨環境、動到權限跟資料的操作。

（指底部）兩個迴圈下面還有 control plane。就算模型想做、使用者也要求做，這六件事還是不能被越過。

你是誰、有哪把金鑰、能碰哪些檔案、花多少錢、留什麼紀錄、出事怎麼救。

先說清楚：「雙向 Harness」是我在這場演講提出的分析框架，不是三家公司的官方名詞。

**轉場**：這張圖是整場的骨架。接下來我不會只是宣稱它，我要用三份原始碼一條一條去驗。

---

# 第 7 頁｜今天不讀整個 repo，只追一個 Tool Call（6:40–7:45）

**畫面**：三欄 repo 卡片、底下五站資料流（小標寫「上一頁那張圖，接下來要在這條資料流上逐段驗證」）

概念到這裡結束。剩下的時間我們讀程式碼。

這是「帶你讀源碼」Track，但我們不會把三個 repo 從頭讀到尾。每一套只回答一個問題，而且這三個問題合起來，正好把上一頁那張雙向圖驗一遍。

（指左）**Gemini CLI**，回答：模型 API 回傳的 function call，在哪一行變成 harness 內部的 tool request？我們讀 `turn.ts` 跟 `scheduler.ts`。

（指中）**OpenAI Codex**，回答：一個 turn 裡面到底發生了幾次推論？我們讀 `turn.rs`。

（指右）**Claude Agent SDK**，情況比較特別。Gemini CLI 跟 Codex 可以直接讀到核心 runtime，Claude Code 的完整 core 並沒有出現在公開 SDK 裡。所以我們讀的是它公開出來的控制邊界，不會假裝讀到了不存在的東西。

（指底部，這裡放慢，這是全場的詞彙表）

底下這五站，是後面每一頁都會用到的詞。

Model output，模型吐出字串。Tool request，變成一筆請求。Policy，准不准做。Execution，真的去跑。Observation，結果送回模型。

記住這五個字，後面就不會迷路。

補一個現況：Google 在 2026 年 5 月宣布個人路線轉向 Antigravity CLI，6 月 18 日之後部分個人登入路線停止服務，但開源專案、企業跟付費 API key 路線都還在。我們今天讀它，是因為它的原始碼特別適合拿來理解 harness。

**轉場**：好，從第一站開始。模型輸出的 function call，在哪一行進入 runtime？

---

# 第 8 頁｜Gemini：Function Call 先變成 Runtime Event（7:45–9:55）

**畫面**：上下兩段 `turn.ts` 節錄、底部藍色結論條

我們看 `packages/core/src/core/turn.ts`。

（指上方 pane）這段是 `Turn.run()`。它在讀 Gemini API 回傳的 response stream。

（逐行帶）第一行，`for await` 跑這個 stream。往下，`getResponseText` 把文字抓出來，如果有文字就 yield 一個 Content event。

（指高亮）再往下，`resp.functionCalls`。這裡是重點。

模型如果決定要用工具，function call 就在這裡。你注意 `Turn.run()` 對文字跟 function call 的處理是對稱的。文字 yield 一個 event，function call 也只是 yield 一個 event。

它沒有去執行任何東西。

（指下方 pane）這是 `handlePendingFunctionCall()`。它做三件事：把模型給的 name 跟 args 包成一個 `ToolCallRequestInfo`，補上 callId、display、traceId；推進 `pendingToolCalls`；然後 return 一個 `ToolCallRequest` event。

（指綠色標籤）這兩段標的是 EXCERPT，代表是從 main branch 直接節錄的，我只刪掉跟這條路徑無關的分支，把括號收合成一行放進投影片。函式名跟事件型別都沒有改。

（指底部，放慢）

所以這一行就是邊界。從模型的角度，它只是產生一個結構化輸出。從 runtime 的角度，這個輸出變成一筆待處理的請求。

這一步還沒有碰到你的檔案。

所以我們不能說「模型執行了一個工具」。比較準確的講法是：模型提出 tool call，harness 決定要怎麼處理。

**轉場**：那接下來會怎麼處理？請求進到 Scheduler，Scheduler 一樣不會馬上執行。

---

# 第 9 頁｜Gemini：為什麼 Tool Call 不能直接執行？（9:55–12:25）

**畫面**：上方六格狀態機、中間 `scheduler.ts` 節錄、底部琥珀色結論條（「Tool call 會卡在 Confirmation。你不點，它進不了 Executing。」）

我們看 `packages/core/src/scheduler/scheduler.ts`。這支在原始碼裡被直接描述成 event-driven tool execution orchestrator。

（指狀態機，一格一格帶）

Tool request 進來，第一個狀態不是 Executing，是 **Validating**。先建 invocation，檢查參數合不合法。

然後跑 **BeforeTool Hook**。

再來是 **Policy Check**。這裡有三個結果：allow、deny、ask_user。

（指 Confirmation）ask_user 會進入 **Confirmation**，等外部輸入。使用者如果選 cancel，現在這個 call 標成 cancelled，後面排隊中的也會被取消。

（指 Scheduled、Executing）走完這些，才進 **Scheduled**，才進 **Executing**。

（指程式碼高亮）程式碼上你看得到這幾個關鍵字：DENY 直接回一個 error result，ASK_USER 進 confirmation，Cancel 會 `cancelAllQueued`。最後這行 `updateStatus(callId, Scheduled)`，只有到這裡才排得進執行佇列。

（指琥珀色標籤）這段標的是 SIMPLIFIED，是依原始碼結構重寫的簡化版。函式名跟 policy 的三個決策值都是真的。

這裡有一個很值得注意的細節。在 non-interactive 模式下，ask_user 會被自動降級成 deny。沒有人可以批准的時候，系統選擇不做，而不是預設放行。

（指底部，放慢）

這是雙向 Harness 的第一個原始碼證據。

你注意這條路徑。Tool call 走到 Confirmation 就停住了，程式在那邊 `await`，等一個外部的回答。

你不點同意，它永遠不會進到 Executing。

所以人不是看完之後在旁邊給意見。你那一下點擊，就是讓這台狀態機往前走的那個輸入。

但這裡也埋了一個問題：如果每一次操作都問人，人很快就會養成直接按同意的習慣。這個問題我們第 15 頁會用資料回來看。

到這裡，一個 tool call 的一生我們追完了。模型吐出字串、變成請求、通過 policy、被批准、真的執行。

（放慢，這裡是接下一頁的關鍵）但請注意一件事。

剛才在 `await` 的是 scheduler，不是模型。

模型早在吐完那串 token 的時候，那一次推論就結束了。它沒有辦法停在半路，等你點同意，等 pytest 跑完。

所以工具執行完之後，結果是在 harness 手上。模型完全不知道。

**轉場**：那模型要怎麼知道？

---

# 第 10 頁｜Codex：一個 Turn 裡，模型被呼叫幾次？（12:25–14:35）

**畫面**：上方一行導引（模型吐完 token 那次推論就結束了）、`turn.rs` 節錄、三張公式卡、底部藍色結論條

答案只有一個：再呼叫模型一次，把 tool result 放進新的 context。

（指畫面上方那行字）模型是一個 stateless 的函式。context 進去，token 出來，中間不能暫停。它沒有 `await`。

所以每多拿到一個 tool result，就必須多跑一次推論。

**工具跑幾次，模型就被呼叫幾次。**

這就是 `codex-rs/core/src/session/turn.rs` 裡 `run_turn()` 那個 loop 存在的理由。

（指最上面兩行註解）這份原始碼在函式前面的註解已經把邏輯講完了。每次 sampling，模型可能回 function call，也可能回 assistant message。如果是 function call，就執行它，把 output 放進下一次 sampling request。

（指 loop）所以核心是一個 loop。

（指高亮）`needs_follow_up`。如果模型不需要再跟進，也沒有 pending input，就把 `last_agent_message` 記下來，break，這個 turn 結束。

否則，執行 tool call，把 output 加回 conversation，再跑一次 sampling。

（指三張公式卡）

如果你修過 RL，這三個式子你已經很熟。沒修過也沒關係，我用白話講一次。

**模型決定**：模型看目前手上的東西，決定下一步做什麼。
**環境回應**：harness 去做，把結果拿回來。
**更新記憶**：結果加回去，下一輪模型看得到。

`needs_follow_up` 就是這個 loop 要不要繼續的條件。

（停一拍）

這裡我想給這段來回一個名字：rollout。

如果你沒接觸過 RL，rollout 就是讓一個決策者在環境裡一直走、走到結束為止的那一整段軌跡。我們平常訓練 tool-use 模型時收的資料，收的就是這種東西。

我不會說 coding agent 就是一個乾淨的 MDP。真實環境有外部副作用，使用者會中途插話，狀態也不是全部看得到。但是用 rollout 來理解這段迴圈，非常自然。

補一句：工具執行本身也不在模型裡。Codex 有獨立的 `ToolCallRuntime`，持有 session、step context、tracker 跟 parallel execution lock，決定哪些工具可以平行、哪些要序列化，還要處理取消跟失敗。

（指底部，放慢）

所以，你按一次 Enter，模型其實被呼叫了很多次。這段來回就是一次 rollout。

**轉場**：如果這段 rollout 跑很久，就會撞到下一個問題。

---

# 第 11 頁｜Codex：Long Context 仍然需要 Harness 管理（14:35–15:40）

**畫面**：上方 context 量表、中間 compaction 程式碼、底部紫色結論條

這一頁跟長上下文最有關係。

很多人的直覺是：只要模型支援 256K、512K，甚至 1M context，agent 就不用管記憶了。

（指量表）但一個跑很久的 session 長這樣。指令跟計畫佔一塊，tool results 佔一大塊，中間狀態佔一塊，最後溢出。

（指程式碼）`run_turn()` 裡面會一直檢查 token status。如果 agent 還需要 follow up，而 token limit 已經到了，就跑 `run_auto_compact`，然後 `continue`。

（指 continue，放慢）

注意最後這個 `continue`。

壓縮完不是重來。是同一段 rollout，帶著一個新的視窗接下去。

**轉場**：那這個新視窗裡面，到底裝了什麼？

---

# 第 12 頁｜Compaction 留下什麼、丟掉什麼、怎麼接下去（15:40–16:50）

**畫面**：上方壓縮前後兩條長條、中間三張答案卡、底部紅色結論條

我們把新視窗打開來看。

（指上面那條）這是壓縮前。指令、tool results、中間狀態，最後溢出。

（指下面那條）這是壓縮後。剩下大概這麼一小條。

裡面裝了三種東西，正好回答三個問題。內容依據是 OpenAI 的 compaction 官方文件。

（指第一張卡）**留下什麼？** 使用者訊息、最近的幾個項目，加上一個 compaction item，那就是壓縮出來的摘要。

官方原話是：壓縮後的視窗通常不只有那個 compaction item，還會留下前一輪的部分項目。

（指第二張卡）**丟掉什麼？** 舊的 assistant 回覆、之前的 tool result、早先讀進來的檔案內容。

這裡有一句話我覺得很有意思。官方文件的 latency tip 直接建議你，把最近一個 compaction item 之前的東西整批丟掉。不是不得已才丟，是設計上就該丟，因為那個 item 已經帶著繼續下去所需要的 context。

（指第三張卡）**怎麼接下去？** 新視窗就是摘要加上保留的項目，回到 `run_turn()` 的 `continue`，同一段 rollout 沒有中斷。

代價寫在下面：每壓縮一次，早先累積的細節就少一層。你在很長的 session 感覺到的品質下降，來自這裡。

（指最底下那條，放慢）

最後這件事我覺得特別值得講。

那個 compaction item 是**加密的**。官方文件的原話是 opaque and not intended to be human-interpretable。而且 server-side compaction 是由伺服器產生的。

換句話說，你的 agent 把什麼記下來、忘了什麼，你自己讀不到。

**轉場**：這件事下一頁會再出現一次，而且更明顯。

---

# 第 13 頁｜Claude：這一輪送進模型的東西，是誰組的？（16:50–18:05）

**畫面**：上方 Query 參數程式碼、中間六層 context 堆疊、底部紫色結論條

前面兩套系統各自處理了兩個能力。

Gemini 讓我們看 Tool Runtime 跟 Trust Boundary。Codex 讓我們看 Agent Loop 跟 State Management。

五個裡面還剩一個沒講，就是 **Context Assembly**。

這一站交給 Claude，因為它是這一層堆得最厚的。

（指程式碼）Claude Agent SDK 的 `Query` 參數本身就是一張清單。

`system_prompt` 決定要不要用內建的、要不要加自己的。`setting_sources` 決定專案、使用者、本機設定要不要讀進來。`agents` 跟 `skills` 是子代理與按需載入的能力。`hooks` 讓你在送出前再改一次。

這些全部都是 Context Assembly 的掛點。

（指層次圖，由上往下帶）

真正送進模型的那一輪，至少疊了這幾層。

最上面是 **base system prompt**，harness 內建，你通常看不到。再來是 **CLAUDE.md 跟專案指令**，每一輪都送。**Skills** 是用到才載入，也就是 progressive disclosure。**Memory 跟 References** 是跨 session 帶過來的。**工具描述**本身也佔 token。最下面是**對話歷史加 tool results**，跑愈久這塊愈大。

（指底部，放慢）

重點是最後這句：這幾層會互相重複，甚至互相衝突。

同一件事，system prompt 講一次、CLAUDE.md 又講一次、skill 裡再講一次。模型要自己決定聽誰的。

第 16 頁我們會看到 Anthropic 怎麼處理這個問題。那個 80% 砍掉的，就是最上面那一層。

**轉場**：三套都讀完了。並排看一次。

---

# 第 14 頁｜三套 CLI，同樣五個能力，不同的切線（18:05–19:05）

**畫面**：六列 × 三欄比較表（左欄每個能力都附一行白話問句）、底部琥珀色結論條

三套讀完了，我們把它們並排看一次。

（指左欄）左邊我除了寫能力名稱，還加了一行白話的問句。因為這五個詞是第 5 頁定義的，隔了九頁，大家可能忘了。

（指第一列）**原始碼公開到哪**，也就是你讀得到多少。Gemini 跟 Codex 的核心全公開，Claude 只有 SDK 公開，CLI 是打包好的。

這一列決定了後面每一列你能看多深。

（指第二列）**Context Assembly，這一輪送什麼給模型。** Gemini 的組裝邏輯就在 core 裡，你讀得到它怎麼組。Codex 把專案規則放在 AGENTS.md。Claude 分成四層，而且會互相衝突。

（指第三列，這一列值得多講兩句）

**Agent Loop，誰決定要不要再跑一輪。** 這兩家的差別很有意思。

Gemini 的 `Turn` 只負責吐事件，它自己不迴圈，要不要再跑一輪是外層決定的。

Codex 相反，迴圈就寫在 `run_turn` 這個函式裡面，`needs_follow_up` 一路控制到底。

同樣一件事，一個把控制權放外面，一個包在裡面。Claude 這一層我們看不到。

（指第四列）**Tool Runtime，工具實際在哪裡執行。** Gemini 是 scheduler 排程，跟主程式同一個行程。Codex 可以平行也可以取消。Claude 是交給另一個行程，也就是 `claude` CLI。

（指第五列）**Trust Boundary，誰決定這件事能不能做。** Gemini 是允許、拒絕、問人三個值，全部在本機。Codex 是本機規則加 auto-review。Claude 是本機 hook 加上伺服器端的分類器。

（指第六列）**State Management，跑很久之後記憶怎麼辦。** Gemini 太長就壓縮。Codex 自動壓縮而且摘要是加密的。Claude 可以 resume 舊 session。

（指底部，放慢）

我想留下的觀察在最下面。

五個能力三家都有，沒有誰少一塊。真正的差別是**切線的位置**：哪一段被搬到伺服器上，你就讀不到，也改不了。

Gemini 幾乎全部在你的機器上，所以最適合拿來讀原始碼。Codex 把記憶的摘要搬上去。Claude 把最後那道安全判斷搬上去。

這不是誰好誰壞，是三種不同的取捨。

**轉場**：接下來換一個方向。當 agent 可以跑更久、確認視窗愈來愈少，人這一端會發生什麼事。

---

# 第 15 頁｜人也需要 Harness：不要把流暢回答當證據（19:05–21:40）

**畫面**：左壞模式、右證據清單、下方三個數字、底部紅色結論條

（指左）先看這個場景。

Agent 說：「完成了，所有測試都通過。」

Human 說：「看起來很合理，Merge。」

我相信在座每個人都做過這件事。語言模型可以用非常流暢、非常有信心的語氣，描述一件沒有被完整驗證的事。

（指右）好的版本應該看得到什麼？改了哪些檔案、實際下了哪些指令、exit code 是多少、跑了哪些測試、有沒有外部副作用、有哪些沒解決的假設、回滾路徑是什麼、誰有權批准。

（停一拍，指下方三個數字）

但我要講的不是「人應該更認真」。而是有資料顯示，人這一端已經失效了。

**第一個數字，97%**。Anthropic 說使用者批准了 97% 的 permission prompt。但同一批人，對完整 plan 的拒絕率是 39%，對單一 permission 只有 3%。

人不是不會判斷，是被問到麻木。

**第二個數字，13.6% 對 89%**。他們找了 1,053 名付費測試者做對照實驗，中途把一個 prompt 換成明顯危險的指令，記錄有沒有人按同意。人只攔下 13.6%，分類器攔下 89%。而且人在一個 session 裡看過 50 次提示之後，攔截率從大約 17% 掉到大約 5%。分類器維持水平。

**第三個數字，62%**。62% 的使用者用過 bypassPermissions 或按過「不要再問」。25% 的互動 session 一開始就在 bypass 模式。

人不只是漏看，是主動把自己的 harness 拆掉。

（指註記行）

先講限制：這些是 Anthropic 自家的研究，不能直接推論到所有環境。他們自己也說，production 的變更仍然應該由人審查。

但這裡有一個設計細節我覺得非常值得講。

（放慢）他們那個分類器，**刻意看不到 Claude 自己的說明文字，也看不到 tool result**。只看使用者說了什麼，還有 agent 實際下了什麼指令。

理由寫在工程文章裡：不要讓 agent 用漂亮的說法把審查者說服。

（指底部）

這正好是我今天要講的那句話，只是他們把它寫進了系統：Human instruction 不是自動合法授權；Agent self-report 也不是完成證據。

所以答案不是叫人看更多確認視窗。附錄 C 有一份 risk-based 的分級表，可以直接拿去用。

**轉場**：講完人這一端，我們回頭看模型那一端最近發生的事。

---

# 第 16 頁｜>80% 砍掉的，到底是哪一種東西？（21:40–23:30）

**畫面**：左紅欄「砍掉的：寫給模型看的字」、右綠欄「砍不掉的：程式碼」、底部綠色結論條

這一頁我要回答兩個問題。砍掉的到底是哪一種東西，還有為什麼 harness 沒事。

（指左欄標題與小字）先講事實。

Anthropic 在 2026 年 7 月說，對 Claude Opus 5、Claude Fable 5 這類比較新的模型，Claude Code 移除了超過 80% 的 base system prompt，而且在他們自己的 coding evaluations 上，沒有測到可量化的退步。

（指左欄四項，一項一項唸灰字那行）

**砍掉的是哪一種？** 我把每一種的長相寫在灰字那行，你們看過就知道我在說什麼。

第一種，**硬規則**。長這樣：`IMPORTANT: 改檔案前一定要先讀過`。這種一條一條的命令，現在交給模型自己判斷。

第二種，**工具教學**。長這樣：`用 Bash 前先 cd 到專案根目錄，例如…`。這種改成把 tool description 本身寫清楚，模型看工具說明就會用。

第三種，**一次講完**。長這樣：`Code review 流程：1. 看 diff 2. 看測試…`。開場就把整套流程寫完，現在改成需要時才載入，也就是 Skill。

第四種，**重複叮嚀**。同一條規則 system prompt 寫過，CLAUDE.md 又寫了一次。只留一份。

這四種有一個共同點：全部都是**寫給模型看的字**，而且全部屬於 Context Assembly 這一層，也就是第 13 頁那疊的最上面幾層。

（指左欄下面的小字）兩個提醒。灰字那幾行是類型示意，不是 Claude Code 的原文，我沒有拿到那份 prompt。另外這也不是 80% 的 context 消失，不是 tools 或 runtime 消失。

（指右欄，放慢）

**那為什麼 harness 沒事？**

你看右邊這四項，全部都是我們這場親手讀過的原始碼。

Agent Loop 是 `run_turn` 裡那個 `loop`，第 10 頁。Tool Runtime 是 Validating 到 Policy 到 Executing 那台狀態機，第 9 頁。Trust Boundary 是 policy 三個值加上伺服器分類器，第 9 頁跟第 14 頁。State Management 是 `run_auto_compact`，第 11 頁。

這四段沒有一段是文字。它們是程式碼。

（指底部，放慢）

所以答案很簡單。

**你可以刪掉一段字。你刪不掉一個 `loop`。**

順帶提一下另一個方向。Dynamic Workflows 讓 Claude 可以自己寫一份 JavaScript workflow，開 subagents、做 fan-out 跟驗證。但那份 workflow 仍然跑在 base harness 上。它不能自己創造 credential，不能解除 sandbox，不能給自己原本沒有的權限。

**轉場**：最後，把這些觀察帶回我自己的工作，也就是訓練模型。

---

# 第 17 頁｜對模型訓練的啟示：不要只收成功 Tool Call（23:30–25:20）

**畫面**：左壞資料集、右完整 trajectory、底部四個評測問題

這是我覺得最值得帶回去的一點。

（指左）很多 tool-use dataset 長這樣：使用者提問、一個完美的 tool call、最後答案。乾淨、漂亮、好標注。

但模型從這種資料裡只學會模仿理想動作，沒學會怎麼從錯誤裡爬回來。

（指右）真實的 harness 裡會發生什麼？

tool not found、invalid params、permission denied、test failed、使用者中途改方向、context compaction、timeout、被取消。

這些不是要清掉的雜訊。它們是 agent policy 應該學會處理的 observation。

（指 Permission Denied 那格，放慢）

我特別想講 permission denied。它是環境給的合法回饋。模型該學的是換一條安全的路，或者停下來問人。不是重試繞過。

（指底部四格）

Agent 的評測也一樣，不能只看最後那段回答寫得漂不漂亮。要看：真的做完了嗎、有沒有動到不該動的、花了多少時間和錢、失敗後爬得起來嗎。

**轉場**：好，收尾。

---

# 第 18 頁｜Prompt 可以變薄，責任不能變薄（25:20–26:30）

**畫面**：上方三張回顧卡（各標頁碼）、中央大字、下方兩行

（指上方三張卡，快速帶）

今天我們從一個 tool call 讀了三套系統。

**Gemini CLI**，第 7 到 8 頁。模型只是「提出」一個 tool call。要不要執行，是 policy 跟你決定的。

**OpenAI Codex**，第 9 到 11 頁。一次 Enter，模型被呼叫很多次。記憶會被壓縮，而且摘要你還讀不到。

**Claude Code**，第 13 頁。送進模型的不是一段 prompt，是好幾層疊起來的。刪掉一層，其他四個能力還在。

（停一拍，走到中央）

模型變強之後，我們確實應該刪掉為舊模型留下的 prompt patch。我們也可以讓模型自己產生 workflow。

但你剛剛看到的那幾段程式碼，不會因為刪掉一段字就消失。

（指大字，放慢，一字一句）

**Prompt 可以變薄，責任不能變薄。**

（指下面那行）

模型決定下一步做什麼。

Harness 決定那一步**能不能做**、做完**看不看得到**、出事**救不救得回來**。

這三件事，沒有一件在模型的權重裡。

（最後一句，慢）

Delegation is not abdication。委派工作，不等於委派責任。

謝謝大家。我們留幾分鐘 Q&A。

---

# Q&A 備答（26:30–30:00）

### Q1：Harness 和 Agent Framework 差在哪？

Agent Framework 通常是開發者用來組 agent 的軟體框架。Harness 更強調實際包在模型外面的執行系統：context 組裝、agent loop、tool runtime、policy、state、執行環境。兩者會重疊，但 harness 更貼近 runtime 行為。

### Q2：模型愈強，Harness 最後會不會消失？

固定的行為規則跟手寫 workflow 會變少，這已經在發生。但 tool execution、credential、sandbox、外部狀態、測試、audit、recovery 不會因為模型變強就消失。Harness 會從「教模型每一步怎麼做」，轉向「提供環境、證據，跟不可越過的邊界」。

### Q3：Auto Mode 是不是代表不需要 human in the loop？

不是。它代表逐個指令問人這種監督方式效果不好。Human loop 應該從「每一步確認」，轉成「風險分級 + plan review + evidence review + 高風險明確批准」。Anthropic 自己也還是建議 production 變更由人審查。

補充一個數字：那個分類器在真實 overeager 動作上的漏抓率是 17%。他們自己說失敗模式是「找到看起來像同意的證據，但沒去檢查那個同意涵不涵蓋這個動作的影響範圍」。跟人的失敗模式一模一樣。

### Q4：為什麼 agent 這麼慢、這麼貴？

因為第 10 頁那個 loop。模型不能暫停等工具，所以每一個 tool result 都要用一次完整的推論送回去。你的任務用了 30 個工具，模型就被呼叫了 30 次以上，而且每一次的 context 都比前一次長。這也是第 11 頁 compaction 存在的原因。

### Q5：為什麼不能只用測試證明 agent 做對？

測試是很重要的 verifier，但測試本身可能不完整、可能被 agent 改掉，也可能蓋不到外部副作用。所以還要看 diff、測試範圍、exit code、log、外部狀態，跟沒解決的假設。

### Q6：「雙向 Harness」會不會只是另一種微管理？

不會。目的不是增加確認次數，是降低無效確認。低風險操作自動執行但留下證據，高風險才升級給人。附錄 C 那張分級表就是這個意思。

### Q7：Claude Code 的原始碼不是外流過嗎？直接讀那份不就好了？

2026 年 3 月 31 日 sourcemap 誤發那次，公開報導的數字是 51 萬行 TypeScript。但就算你全部讀完，第 14 頁 Trust Boundary 那一列的伺服器端還是不在裡面，因為它跑在伺服器上。另外，誤發不等於授權，那是別人的專有程式碼，我今天的投影片沒有使用它。

### Q8：Gemini CLI 已經轉向 Antigravity CLI，讀它還有意義嗎？

有。我們讀它不是因為它代表 Google 現在的產品方向，是因為它是一套公開、結構清楚、適合研究 harness 的核心實作。而且 Antigravity CLI 跟 Antigravity 2.0 共用 server-side agent harness，概念是連續的。

### Q9：你的 80% 那個數字可靠嗎？

那是 Anthropic 自己的 coding evaluations 結果，公開文章沒有提供足以獨立重現的完整樣本跟評測細節。我引用它是因為方向有意義，不是因為它是可重現的 benchmark。

---

# 現場提醒

**一定要講到的三句話**

1. Tool Call 是 action proposal，不是已完成的 action。（第 8 頁）
2. Human instruction 不是自動合法授權；Agent self-report 也不是完成證據。（第 15 頁）
3. Prompt 可以變薄，責任不能變薄。（第 18 頁）

**時間不夠時可以砍的**

- 第 4 頁（Tool-use 是能力）壓到 40 秒，只講「左邊學得會、右邊學不會」跟底下那句英文。
- 第 12 頁（compaction 細節）壓到 40 秒，只講三張卡的標題跟最底下那句加密。
- 第 17 頁（訓練啟示）壓到 1 分鐘，只講 permission denied 那一格。

**絕對不要砍的**

- 第 8 頁跟第 9 頁。這兩頁是整場「帶你讀源碼」的核心，其他都是鋪陳跟延伸。
- 第 15 頁那三個數字。這是全場唯一有實證支撐的段落。

**誠實邊界**

- 第 8 頁標 EXCERPT（綠色）：從 main branch 直接節錄。
- 第 8、9、10、12 頁標 SIMPLIFIED（琥珀色）：依原始碼結構重寫，函式名跟型別是真的。
- 有人問到細節時，直接說「這頁是簡化版，完整的在附錄 A 的連結」。

**操作**

- `←` `→` 換頁，`F` 全螢幕，`E` 進編輯模式，數字鍵直接跳頁。
- 附錄三頁不算在 26:30 裡，Q&A 時再跳過去。
