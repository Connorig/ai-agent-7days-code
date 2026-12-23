# Day5 LangGraph 状态机骨架（未实测：沙盒未装 langgraph，照官方文档写法，本地 pip install langgraph 后验证）
# 思路：状态在节点间流转，条件边决定下一步。先看懂结构，再跑通。
# 官方文档：https://langchain-ai.github.io/langgraph/
from typing import TypedDict
from langgraph.graph import StateGraph, END

class State(TypedDict):
    question: str
    draft: str
    ok: bool

def write_draft(s: State) -> State:
    return {**s, "draft": f"关于「{s['question']}」的草稿", "ok": len(s["question"]) > 3}

def revise(s: State) -> State:
    return {**s, "draft": s["draft"] + "（已修订）", "ok": True}

g = StateGraph(State)
g.add_node("write", write_draft)
g.add_node("revise", revise)
g.set_entry_point("write")
g.add_conditional_edges("write", lambda s: END if s["ok"] else "revise")
g.add_edge("revise", END)

if __name__ == "__main__":
    app = g.compile()
    print(app.invoke({"question": "什么是RAG", "draft": "", "ok": False}))
