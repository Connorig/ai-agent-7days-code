# Day4 工具调用最小演示（纯标准库，已实测）：模型决定调哪个工具，代码负责执行
# 这里用规则模拟模型的“选工具”一步；接真模型时把 choose_tool 换成 API 返回的 tool_calls。
import ast, operator

OPS = {ast.Add: operator.add, ast.Sub: operator.sub,
       ast.Mult: operator.mul, ast.Div: operator.truediv}

def calc(expr):  # 只允许四则运算，不用 eval
    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant): return n.value
        if isinstance(n, ast.BinOp): return OPS[type(n.op)](ev(n.left), ev(n.right))
        raise ValueError("不支持的表达式")
    return ev(ast.parse(expr, mode="eval"))

def weather(city):  # 演示用假数据，接真接口时替换函数体
    return f"{city} 今天多云，演示数据"

TOOLS = {"calc": calc, "weather": weather}

def choose_tool(text):
    if "天气" in text: return "weather", text.split("天气")[0].strip() or "上海"
    return "calc", text

if __name__ == "__main__":
    for q in ["上海天气", "12*8+5"]:
        name, arg = choose_tool(q)
        print(q, "->", name, "->", TOOLS[name](arg))
