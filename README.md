# AI 劇場的數位員工 Skills｜AI Theater Digital-Employee Skills

> **先有雞還是先有蛋？先有 demo，還是先有劇場？**
> 每一集【AI 劇場】都可能長出一個真的數位員工。我們先拍短片，再把片裡的 AI 員工做成你的 Claude Code、Codex 或任何 AI agent 都能裝上的 Skill。

📺 頻道 EmilyDuet：https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ ｜ 🔔 訂閱：https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ?sub_confirmation=1
▶️ AI 劇場播放清單：https://www.youtube.com/playlist?list=PLHfrjDVEc8Ts
📱 1 分鐘總覽 Short：https://youtu.be/GgfpSuPzf3c

## 員工名冊（目前 4 位，持續增加，依劇場集數排序）
| 集數 | 數位員工 Skill | 做什麼 | 分類 | 它的故事 | 介紹 Short | 狀態 |
|---|---|---|---|---|---|---|
| F02 | [洗衣店數位員工](https://github.com/emilyduet/ai-theater-f02-laundry-notes) | 洗法、取件、修補問答，收據備註變待辦；賠償客訴交給老闆 | `門市` `客服` | [《媽媽的備註欄》](https://youtu.be/d6eyYjjGSIw) | [看 Short](https://youtu.be/ozuIvUDO38o) | 🧪 demo |
| F07 | [颱風夜熱線分流員](https://github.com/emilyduet/ai-theater-f07-storm-hotline) | 來電分類、查派案流程；沒有聲音、判斷不了的轉給值班的人 | `客服` `公共服務` | [《等您先掛》](https://youtu.be/Itrx7uIqstI) | [看 Short](https://youtu.be/HtOlFYqkNl0) | 🧪 demo |
| F28 | [扣款盤點助理](https://github.com/emilyduet/ai-theater-f28-cancel-subscriptions) | 找出每月固定扣款、整理取消步驟；本人沒說取消就不取消 | `家庭` `理財` | [《取消訂閱》](https://youtu.be/Ai2Q38OHzco) | [看 Short](https://youtu.be/lAkN5VcH8TU) | 🧪 demo |
| F35 | [婚禮致詞改稿助理](https://github.com/emilyduet/ai-theater-f35-wedding-speech) | 用說話者口吻寫致詞，記住每次退稿理由 | `寫作` `家庭` | [《第四十七版》](https://youtu.be/CnkGVJiAF7Q) | [看 Short](https://youtu.be/iM4Jqy0N8fQ) | 🧪 demo |

> 這個表由 `skills.json` 自動產生（`python build_readme.py`），請不要手改表格。

## 每個 Skill 都一樣的結構
- `SKILL.md`：工作守則，裝進 `~/.claude/skills/` 或 `~/.codex/skills/`，或把 repo 連結交給你的 AI agent。
- `knowledge/`：工作手冊（RAG 知識庫），換成你自己的手冊就是你的員工。
- `python web.py --brain claude|codex`：本機 RAG 問答網頁。大腦是 **Claude Code CLI** 或 **Codex CLI**，需要你自己的訂閱並先登入；本專案不讀取任何金鑰。
- 「哪些事一定交給人」寫在程式裡，不交給模型決定。
- ⚠ 全部都是 **demo**：手冊是範例，不是任何單位的正式規定。用法與限制請看各 repo 的 README。

## 目前都是概念性 Skill｜需要客製化？
這裡的每一位數位員工都是**概念性的示範 Skill**，不是可以直接上線的產品。想把它做成你自己的版本（換成貴公司的手冊、接上你們的系統、加上你們的規則），歡迎來信討論客製化開發：

📮 **iii.emily.duet@gmail.com**

## English
A growing roster of "digital employee" Skills, one per AI Theater film episode (currently 4). Each repo has a `SKILL.md` for Claude Code / Codex / any agent, a sample markdown knowledge base, and a local RAG Q&A web app powered by your own logged-in Claude Code CLI or Codex CLI. All are concept demos — see each repo for usage and limitations. For custom development, email **iii.emily.duet@gmail.com**.

MIT License © 2026 EmilyDuet
