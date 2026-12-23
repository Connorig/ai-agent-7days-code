# Day3 最小可运行演示：父子分块 + BM25 + RRF 融合（纯标准库，无需下载模型）
# 运行：python3 day3_rag_minimal.py（纯标准库，已实测）
import math, re
from collections import Counter

DOCS = [
    ("报销制度", "差旅报销标准如下。型号 XR-908 设备差旅补贴每天 300 元，住宿上限 500 元，超支需主管审批。普通出差补贴每天 200 元。"),
    ("请假制度", "年假申请需提前三天提交，病假需提供医院证明，事假单次不超过五天。"),
    ("设备管理", "XR-908 是公司配发的测试设备，借用需登记，损坏照价赔偿，归还时检查配件。"),
]

def chunks(text, size):
    return [text[i:i+size] for i in range(0, len(text), size)]

# 父子分块：小块负责命中，父段落负责给模型完整语境
children = []  # (child_text, parent_id)
parents = {}
for pid, (title, text) in enumerate(DOCS):
    parents[pid] = f"《{title}》{text}"
    for c in chunks(text, 24):          # 演示用 24 字；正文口径 256/1024 按比例放大即可
        children.append((c, pid))

def tokens(s):
    # 中文按单字+型号整词；生产环境建议换 jieba 分词
    return re.findall(r"[A-Za-z]+-?\d+|[一-鿿]", s.lower())

# BM25
N = len(children)
df = Counter()
tfs = []
for c, _ in children:
    tf = Counter(tokens(c)); tfs.append(tf)
    for t in tf: df[t] += 1
avgdl = sum(sum(tf.values()) for tf in tfs) / N

def bm25(query, k=5):
    q = tokens(query); scores = []
    for i, tf in enumerate(tfs):
        dl = sum(tf.values()); s = 0.0
        for t in q:
            if t not in tf: continue
            idf = math.log(1 + (N - df[t] + 0.5) / (df[t] + 0.5))
            s += idf * tf[t] * 2.2 / (tf[t] + 1.2 * (0.25 + 0.75 * dl / avgdl))
        scores.append((s, i))
    return [i for s, i in sorted(scores, reverse=True) if s > 0][:k]

def rrf(rank_lists, k=60):
    score = Counter()
    for lst in rank_lists:
        for rank, idx in enumerate(lst):
            score[idx] += 1 / (k + rank + 1)
    return [i for i, _ in score.most_common()]

if __name__ == "__main__":
    q = "XR-908 差旅补贴标准是什么"
    hits = rrf([bm25(q)])   # 向量路同理：把向量检索的排名列表一起传进 rrf([...])
    seen = []
    for i in hits:
        pid = children[i][1]
        if pid not in seen: seen.append(pid)
    print("问题:", q)
    for pid in seen[:2]:
        print("命中父段落:", parents[pid])
