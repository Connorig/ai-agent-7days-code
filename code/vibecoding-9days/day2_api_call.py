# Day2 第一次 API 调用（纯标准库 urllib；无 Key 时走本地 mock，已实测 mock 路径）
# 真调用：设置环境变量 LLM_API_KEY / LLM_BASE_URL / LLM_MODEL 后运行。
# Key 只放环境变量，不要写进代码、不要发到聊天或仓库。
import json, os, urllib.request

def mock_reply(prompt):
    return {"choices": [{"message": {"content": f"[mock] 收到：{prompt[:30]}..."}}]}

def call_llm(prompt):
    key = os.environ.get("LLM_API_KEY")
    if not key:
        return mock_reply(prompt)
    base = os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1")
    model = os.environ.get("LLM_MODEL", "gpt-4o-mini")
    req = urllib.request.Request(
        base.rstrip("/") + "/chat/completions",
        data=json.dumps({"model": model,
                         "messages": [{"role": "user", "content": prompt}]}).encode(),
        headers={"Authorization": f"Bearer {key}",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

if __name__ == "__main__":
    print(call_llm("用一句话解释什么是 Token")["choices"][0]["message"]["content"])
