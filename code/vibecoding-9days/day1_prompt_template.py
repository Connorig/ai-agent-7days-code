# Day1 提示词模板：角色+上下文+示例+结构化输出（纯标准库，已实测）
# 用法：python3 day1_prompt_template.py
TEMPLATE = """你是一名{role}。
背景：{context}
任务：{task}
输出格式：只输出 JSON，字段为 {fields}，不要多余解释。
示例：{example}"""

def build(role, context, task, fields, example):
    return TEMPLATE.format(role=role, context=context, task=task,
                           fields=fields, example=example)

if __name__ == "__main__":
    print(build(
        role="公众号编辑",
        context="读者是互联网打工人，文章要口语化",
        task="把下面这段技术说明改写成 100 字以内的口语版：RAG 是检索增强生成",
        fields='{"title": "标题", "body": "正文"}',
        example='{"title": "给AI配个资料库", "body": "..."}'))
