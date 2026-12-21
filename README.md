# AI 劇場的數位員工 Skills｜AI Theater Digital-Employee Skills

> **先有雞還是先有蛋？先有 demo，還是先有劇場？**
> 我們先拍了原創短片系列【AI 劇場】，再把片裡的 AI 員工，做成你自己的 Claude Code、Codex 或任何 AI agent 都能裝上的 Skill。

📺 頻道 EmilyDuet：https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ ｜ 🔔 訂閱：https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ?sub_confirmation=1
▶️ AI 劇場播放清單：https://www.youtube.com/playlist?list=PLHfrjDVEc8Ts

| 數位員工 Skill | 做什麼 | 它的故事 |
|---|---|---|
| [洗衣店數位員工](https://github.com/emilyduet/ai-theater-f02-laundry-notes) | 洗法、取件、修補問答，收據備註變待辦；賠償客訴交給老闆 | F02《媽媽的備註欄》 https://youtu.be/d6eyYjjGSIw |
| [颱風夜熱線分流員](https://github.com/emilyduet/ai-theater-f07-storm-hotline) | 來電分類、查派案流程；沒有聲音、判斷不了的轉給值班的人 | F07《等您先掛》 https://youtu.be/Itrx7uIqstI |
| [扣款盤點助理](https://github.com/emilyduet/ai-theater-f28-cancel-subscriptions) | 找出每月固定扣款、整理取消步驟；本人沒說取消就不取消 | F28《取消訂閱》 https://youtu.be/Ai2Q38OHzco |
| [婚禮致詞改稿助理](https://github.com/emilyduet/ai-theater-f35-wedding-speech) | 用說話者口吻寫致詞，記住每次退稿理由 | F35《第四十七版》 https://youtu.be/CnkGVJiAF7Q |

## 每個 Skill 都一樣的結構
- `SKILL.md`：工作守則，裝進 `~/.claude/skills/` 或 `~/.codex/skills/`，或把 repo 連結交給你的 AI agent。
- `knowledge/`：工作手冊（RAG 知識庫），換成你自己的手冊就是你的員工。
- `python web.py --brain claude|codex`：本機 RAG 問答網頁。大腦是 **Claude Code CLI** 或 **Codex CLI**，需要你自己的訂閱並先登入；本專案不讀取任何金鑰。
- 「哪些事一定交給人」寫在程式裡，不交給模型決定。

使用方式與限制，請看各 repo 的 README。

## English
Each linked repo is a "digital employee" Skill from EmilyDuet's AI Theater films: a `SKILL.md` for Claude Code / Codex / any agent, a markdown knowledge base, and a local RAG Q&A web app powered by your own logged-in Claude Code CLI or Codex CLI. See each repo for usage and limitations.

MIT License © 2026 EmilyDuet
