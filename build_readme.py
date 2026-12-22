"""從 skills.json 產生 README.md。新增員工：在 skills.json 加一筆，執行 python build_readme.py。"""
import json
from pathlib import Path
H = Path(__file__).parent; S = json.loads((H / "skills.json").read_text(encoding="utf-8"))
sk = sorted(S["skills"], key=lambda s: int(s["ep"][1:])); n = len(sk)
STATUS = {"demo": "🧪 demo", "planned": "📝 規劃中", "stable": "✅ 穩定"}
rows = "\n".join(
    f"| {s['ep']} | [{s['role']}](https://github.com/emilyduet/{s['repo']}) | {s['does']} | {' '.join('`'+t+'`' for t in s.get('tags', []))} | "
    f"[《{s['film']}》]({s['film_url']}) | {'[看 Short](' + s['short_url'] + ')' if s.get('short_url') else '即將上線'} | {STATUS.get(s['status'], s['status'])} |" for s in sk)
(H / "README.md").write_text(f"""# AI 劇場的數位員工 Skills｜AI Theater Digital-Employee Skills

**{n} 個可以裝進 Claude Code、Codex 的 AI 員工 Skill：排班、對帳、寫履歷、會議記錄、防詐、旅遊行程……每個都有本機問答網頁，不用金鑰。**

*{n} free, source-available AI-employee skills for Claude Code and Codex: shift scheduling, bookkeeping checks, resumes, meeting minutes, scam alerts, travel planning and more. Each has a local Q&A web page; no API keys needed. (UI and sample data in Traditional Chinese.)*

🧪 **已經完整實測、附每一步截圖：**[小店排班助理](https://github.com/emilyduet/ai-theater-f46-new-year-shift)（Claude 排 21 個班，程式逐格檢查）｜[看實測 Short](https://youtu.be/MCVs8Z79M6I)。其他會陸續補上。

> **先有雞還是先有蛋？先有 demo，還是先有劇場？**
> 每一集【AI 劇場】都可能長出一個真的數位員工。我們先拍短片，再把片裡的 AI 員工做成你的 Claude Code、Codex 或任何 AI agent 都能裝上的 Skill。

📺 頻道 EmilyDuet：{S['channel']} ｜ 🔔 訂閱：{S['channel']}?sub_confirmation=1
▶️ AI 劇場播放清單：{S['playlist']}
📱 1 分鐘總覽 Short：https://youtu.be/GgfpSuPzf3c

## 員工名冊（目前 {n} 位，持續增加，依劇場集數排序）
| 集數 | 數位員工 Skill | 做什麼 | 分類 | 它的故事 | 介紹 Short | 狀態 |
|---|---|---|---|---|---|---|
{rows}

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
A growing roster of "digital employee" Skills, one per AI Theater film episode (currently {n}). Each repo has a `SKILL.md` for Claude Code / Codex / any agent, a sample markdown knowledge base, and a local RAG Q&A web app powered by your own logged-in Claude Code CLI or Codex CLI. All are concept demos — see each repo for usage and limitations. For custom development, email **iii.emily.duet@gmail.com**.

授權：[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。可以分享和修改，請標示 EmilyDuet 並附上原版連結；不可以商業使用。

Licensed under CC BY-NC 4.0 © 2026 EmilyDuet
""", encoding="utf-8")
print("README rebuilt:", n, "skills")
