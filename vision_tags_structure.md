# AI102 - Vision API structure（tags / objects / result）

## ① Important points
- tags[0] は「タグオブジェクト全体」
- name / confidence はその中の属性

---

## ② JSON structure (basic)
"tags": [
    {
        "name": "person",
        "confidence": 0.905
    }
]

対応関係：
- tags → リスト []
- tags[0] → 1つ目のオブジェクト {}
- tags[0].name → "person"
- tags[0].confidence → 0.905

---

## ③ Structure image
tags
 └ [0]
     ├ name = "person"
     └ confidence = 0.905

---

## ④ Important rules for exam and pratics
- [] → index（[0]）
- {} → .でアクセス

例：
obj.tags[0].name

---

## ⑤ 2 tags in json structure

① 画像全体
"tagsResult": {
    "values": [
        {"name": "text"},
        {"name": "clothing"}
    ]
}

→ result.tags.list[0]

---

② objectごと
"objectsResult": {
    "values": [
        {
            "boundingBox": {...},
            "tags": [
                {"name": "person"}
            ]
        }
    ]
}

→ obj.tags[0]

---

## ⑥ What is boundingBox？
"x": 655,
"y": 83,
"w": 263,
"h": 605

意味：
- x, y → 左上の位置
- w → 幅
- h → 高さ

👉 「どこにあるか」を示す

---

## ⑦ Why only tags[0] exists？
- object detection は通常1ラベル
- ただし複数になる可能性あり

安全な書き方：
for tag in obj.tags:
    print(tag.name)

---

## ⑧ What is :.4f ？
f"{confidence:.4f}"

意味：
- 小数点以下4桁で表示

例：
0.905123 → 0.9051

---

## ⑨ Differences between result and response
- APIの違いではない
- ただの変数名

例：
result = client.analyze(...)
response = client.responses.create(...)

👉 変数名は一致させる必要あり

---

## ⑩ Mistake example
❌ tags[0] = "person"
⭕ tags[0] = {name + confidence}

❌ confidence = tags[1]
⭕ confidence = tags[0].confidence

❌ response を使う
⭕ result に統一

---

## ⑪ Code to check
print(obj.tags[0])
print(obj.tags[0].name)
print(obj.tags[0].confidence)

---

## ⑫ to end...
- tags = リスト
- tags[0] = 1件のデータ
- name / confidence = その中身