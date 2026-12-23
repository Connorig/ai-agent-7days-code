# Day7 Agent 最小循环（纯标准库，已实测）：感知->决策->行动->观察，带步数上限防死循环
# 真 Agent 把 decide() 换成模型调用；工具表复用 Day4 的写法。

def decide(goal, history):
    if not history: return ("search", goal)
    if len(history) == 1: return ("summarize", history[0])
    return ("done", history[-1])

TOOLS = {
    "search": lambda q: f"关于「{q}」的检索结果（演示）",
    "summarize": lambda t: f"总结：{t}",
}

def run(goal, max_steps=5):
    history = []
    for step in range(max_steps):
        action, arg = decide(goal, history)
        print(f"第{step+1}步 决策={action}")
        if action == "done":
            return arg
        history.append(TOOLS[action](arg))
    return "达到步数上限，停止（防死循环）"

if __name__ == "__main__":
    print(run("整理RAG入门资料"))
