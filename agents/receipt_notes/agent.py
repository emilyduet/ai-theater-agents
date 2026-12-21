"""F02《媽媽的備註欄》— AI 數位員工讀洗衣店收據備註，轉成待辦；做不到的事，標出來留給人。
Reads laundry-receipt notes, turns them into tasks, and flags what a machine cannot do."""
import re

RULES = [  # (pattern, task type, can the agent do it?)
    (r"燙|熨", "燙衣", True), (r"(\d+)\s*點.*取|取件", "提醒取件", True),
    (r"釦|扣子|縫", "補釦/修補", True), (r"不要漿|不漿|輕洗", "特殊洗法", True),
    (r"燈|等他|陪|留著", "人的事", False),
]
SAMPLE = [
    {"no": "0412", "name": "王先生", "note": "襯衫不要漿，週五 6 點取"},
    {"no": "0413", "name": "林太太", "note": "西裝第二顆扣子掉了，幫忙縫"},
    {"no": "0414", "name": "爸爸", "note": "晚上的燈，請幫他留著。"},
]


def classify(note):
    hits = [(t, ok) for pat, t, ok in RULES if re.search(pat, note)]
    return hits or [("一般清洗", True)]


def run(brain, receipts=SAMPLE):
    out = []
    for r in receipts:
        hits = classify(r["note"])
        human = [t for t, ok in hits if not ok]
        out.append({**r, "tasks": [t for t, ok in hits if ok], "for_human": human,
                    "reply": None if human else brain.think(
                        "receipt_reply", "你是老洗衣店的 AI 數位員工，回覆要短、客氣。",
                        f"客人備註：{r['note']}。請回覆客人。")})
    return out


def show(res):
    for r in res:
        print(f"#{r['no']} {r['name']}｜備註：{r['note']}")
        if r["tasks"]: print("  ✔ 我會做：" + "、".join(r["tasks"]))
        if r["for_human"]: print("  ✋ 這件我做不到，留給人：" + r["note"])
        if r["reply"]: print("  ↳ " + r["reply"])
