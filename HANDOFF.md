# HANDOFF：新增一位數位員工（每集 AI 劇場一位）

固定流程，照順序做：

1. **建 repo**
   - 在產線資料夾的 `ai_theater_repos/_content/fNN/` 放 `employee.json`、`SKILL.md`、`knowledge_*.md`（工作手冊，用「## 標題」分段，把常見問法寫進標題或內文）。
   - 執行 `python gen_repos.py` 產生 repo，`python -m unittest` 要全過。
   - 先問使用者同意，再用 `gh repo create emilyduet/ai-theater-fNN-<slug> --public --source . --push`。
2. **登記清單**：在本 repo 的 `skills.json` 加一筆（ep、film、role、tags、repo、film_url、short_url 先留空、status=demo、does）。
3. **重新產生 README**：`python build_readme.py`，commit、push。不要手改 README 的表格。
4. **做 Short**：用 Claude CLI 實際問 3 題（第 3 題是要交給人的情境）存成 qa，截圖後照 sales kit 結構產出：寫實封面加角色名 → 痛點 → Skill 介紹 → 實際操作 3 題 → 賣點 → 導回 AI 劇場。上方浮水印「先有雞還是先有蛋？先有 demo，還是先有劇場」。
5. **補互相導流的連結**（目標公開或推上之後才放，放完讀回確認）：
   - `skills.json` 填 `short_url` → 重新產生 README。
   - 該員工 repo 的 README 補介紹 Short 連結。
   - Short 說明欄：repo＋劇場正片；在 YouTube 後台把相關影片設成劇場正片，並加入 AI 劇場播放清單。
   - 劇場正片說明欄：先讀回原文，只在最前面加一行 repo＋Short 連結。

總覽 Short 的口播不講死數量：「每一集 AI 劇場都可能長出一個真的數位員工」，片尾導到本 repo。
