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

> **先有雞還是先有蛋？先有 demo，還是先有劇場？**
> 每一集【AI 劇場】都可能長出一個真的數位員工。我們先拍短片，再把片裡的 AI 員工做成你的 Claude Code、Codex 或任何 AI agent 都能裝上的 Skill。

📺 頻道 EmilyDuet：{S['channel']} ｜ 🔔 訂閱：{S['channel']}?sub_confirmation=1
▶️ AI 劇場播放清單：{S['playlist']}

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

## English
A growing roster of "digital employee" Skills, one per AI Theater film episode (currently {n}). Each repo has a `SKILL.md` for Claude Code / Codex / any agent, a sample markdown knowledge base, and a local RAG Q&A web app powered by your own logged-in Claude Code CLI or Codex CLI. All are demos — see each repo for usage and limitations.

MIT License © 2026 EmilyDuet
""", encoding="utf-8")
print("README rebuilt:", n, "skills")
