# AI Theater Agents｜AI 劇場裡的 AI 員工，真的做出來了

> 先有雞還是先有蛋？我們是先拍了短片，才寫出這些 AI 代理。
> Chicken or egg? We made the short films first — then built the agents in them.

📺 頻道 EmilyDuet：https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ ｜ 🔔 訂閱：https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ?sub_confirmation=1

EmilyDuet 的原創短片系列【AI 劇場】裡，每一集都有一位 AI 員工／AI 代理。
這個 repo 是總覽（破題）：四位放在一起跑。**每一位也都有自己的獨立 repo**（表格第一欄），可以單獨安裝使用。
這裡把其中四位做成可以執行的小程式：沒有金鑰也能用 mock 模式離線跑，有金鑰可以接 Claude、OpenAI 或 Codex CLI。

| Agent（獨立 repo） | 做什麼 / What it does | 劇場集數 / Film | 介紹 Short / Demo Short |
|---|---|---|---|
| [`receipt_notes`](https://github.com/emilyduet/ai-theater-f02-laundry-notes) | 讀洗衣店收據備註→待辦；做不到的事標出來留給人 | F02《媽媽的備註欄》 https://youtu.be/d6eyYjjGSIw | （Short 公開後補上） |
| [`hotline_triage`](https://github.com/emilyduet/ai-theater-f07-storm-hotline) | 颱風夜熱線分流；沒有聲音的電話轉給值班的人 | F07《等您先掛》 https://youtu.be/Itrx7uIqstI | （Short 公開後補上） |
| [`subscription_audit`](https://github.com/emilyduet/ai-theater-f28-cancel-subscriptions) | 找出每月固定扣款，一項一項問，本人沒回答就不取消 | F28《取消訂閱》 https://youtu.be/Ai2Q38OHzco | （Short 公開後補上） |
| [`speech_drafter`](https://github.com/emilyduet/ai-theater-f35-wedding-speech) | 婚禮致詞改稿，記住每一次「不行」的理由 | F35《第四十七版》 https://youtu.be/CnkGVJiAF7Q | （Short 公開後補上） |

完整播放清單 / Playlist: https://www.youtube.com/playlist?list=PLHfrjDVEc8Ts

## 安裝與執行（繁中）
需要 Python 3.9 以上，不需要安裝任何套件。
```bash
git clone <this repo> && cd ai_theater_agents
python web.py                     # 網頁介面 → http://127.0.0.1:8765
python run.py all                 # mock 模式，離線、免金鑰
python run.py hotline_triage      # 只跑一個
python -m unittest -v             # 測試
```
接真的模型（會產生 API 費用）：
```bash
export ANTHROPIC_API_KEY=...   ; python run.py all --brain claude
export OPENAI_API_KEY=...      ; python run.py all --brain openai
python run.py all --brain codex      # 需要已登入的 Codex CLI
```
金鑰只從環境變數讀，程式裡沒有任何金鑰。參考 `.env.example`。

## Quick start (English)
Python 3.9+, standard library only.
```bash
python web.py                           # web UI at http://127.0.0.1:8765
python run.py all                       # offline mock mode, no key needed
python run.py all --brain claude        # needs ANTHROPIC_API_KEY (paid API)
python run.py all --brain openai        # needs OPENAI_API_KEY (paid API)
python run.py all --brain codex         # uses your local Codex CLI
python -m unittest -v
```
Keys are read from environment variables only. See `.env.example`.

## 設計 / Design
- `theater/brain.py`：共用大腦介面 `think(task, system, prompt)`，四種實作 mock / claude / openai / codex。
- 每個 agent 的「規則」（分類、判斷要不要交給人）是寫死的程式，大腦只負責寫字。所以換模型不會改變「哪些事要交給人」。
- Rules (classification, hand-off to humans) are plain code; the brain only writes text. Swapping models never changes what gets handed to a human.

範例資料都是虛構的。Sample data is fictional.

MIT License © 2026 EmilyDuet
