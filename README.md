<div align="center">

<img src="assets/avatar_aiplus.png" width="96" alt="初识 AI 实验室" />

# 🚀 初识 AI 实验室 · 全栈 AI Agent 与 Vibe Coding 实战源码库

**主理人：康纳博士（Dr. Connor）** · 博士学历 · 6 年一线大厂研发与架构经验 · 自 2022 年起深耕 LLM 与 AI Agent 工程落地

**纯免费开源分享 · 不卖课 · 不套路 · 拒绝网盘吃灰**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Series: 7-Day Agent](https://img.shields.io/badge/7天%20AI%20Agent%20实战-已完结-07C160)](https://github.com/Connorig/ai-agent-7days-code)
[![Series: 9-Day Vibe Coding](https://img.shields.io/badge/9天%20Vibe%20Coding-连更中-FFE14D)](code/vibecoding-9days)

</div>

---

## 📲 一键获取完整知识库 & 31 页《Agent 开发系统手册》

> 扫码关注微信公众号 **「初识 AI 实验室」**，后台回复关键词 **`学习`**（或点击自定义菜单 **「资料领取」**），即可免费自取：
> - **22 篇全栈 AI 工程飞书在线知识库**（持续更新，手机电脑随时查）
> - **31 页《Agent 开发系统手册》完整 PDF**
> - **全系列可运行源码包** + **大厂 AI 应用/RAG/Agent 高频面试题 & STAR 模板**

<div align="center">
  <img src="assets/wechat_promo_banner.png" width="880" alt="初识 AI 实验室 扫码领全套免费资料" />
</div>

<br/>

<div align="center">
  <table>
    <tr>
      <td align="center">
        <img src="assets/wechat_qr.png" width="220" alt="初识 AI 实验室 微信公众号二维码" /><br/>
        <b>微信扫码关注「初识 AI 实验室」</b><br/>
        后台回复 <code>学习</code> 免费领全套
      </td>
      <td align="center">
        <img src="assets/wechat_menu_card.png" width="380" alt="菜单资料领取指引图" /><br/>
        <b>自定义菜单「资料领取」直达指引</b>
      </td>
    </tr>
  </table>
</div>

---

## 📚 路线一：7 天 AI Agent 实战（工程主线 · 已完结）

| 天数 | 主题 | 核心实战内容 |
| :---: | :--- | :--- |
| **Day 1** | 路线总纲 + 首个最小 Agent | ReAct 循环骨架 + 4 段可运行源码 |
| **Day 2** | LangChain & 本地 RAG 入门 | LCEL 流水线 + Chroma 向量检索 + `@tool` 升级 |
| **Day 3** | 生产级 RAG 2.0 + LangGraph | BM25 + 向量混合召回 + RRF + Rerank + 状态机防死循环 |
| **Day 4** | AI 开发者的 Python 极速补齐 | 8 块够用清单 + 3 天计划 + 38 行实战代码 |
| **Day 5** | MCP 安全接入真实数据库 | 只读账号 + 参数化防注入 + 租户隔离三层防线 |
| **Day 6** | 8 种主流 Agent 框架 & 5 种模式 | 一屏选型对比（LangGraph / Dify / CrewAI / OpenAI SDK 等） |
| **Day 7** | 大厂 AI 面试通关（收官篇） | 5 分钟 STAR 项目拆解 + 10 道高频八股 + 模拟面试官提示词 |

---

## ⚡ 路线二：Vibe Coding 9 天 AI 应用开发入门（连更中）

面向会用 AI 聊天、想做出能用小应用的打工人 / 学生，**每天 1–2 小时，产出都是最小可用版**（示例代码均在本仓库 [`code/vibecoding-9days/`](code/vibecoding-9days/)）：

| 天数 | 主题 | 示例代码 | 本地测试状态 |
| :---: | :--- | :--- | :---: |
| **Day 1** | 提示词四件套（角色/上下文/示例/JSON） | [`day1_prompt_template.py`](code/vibecoding-9days/day1_prompt_template.py) | ✅ 已实测 |
| **Day 2** | Token 与 API 首次调用（含 mock 通路） | [`day2_api_call.py`](code/vibecoding-9days/day2_api_call.py) | ✅ mock 已实测 |
| **Day 3** | 纯标准库 RAG（父子分块 + BM25 + RRF） | [`day3_rag_minimal.py`](code/vibecoding-9days/day3_rag_minimal.py) | ✅ 已实测 |
| **Day 4** | Tool Calling 工具调用与安全校验 | [`day4_tool_calling.py`](code/vibecoding-9days/day4_tool_calling.py) | ✅ 已实测 |
| **Day 5** | LangGraph 状态机骨架 | [`day5_langgraph_skeleton.py`](code/vibecoding-9days/day5_langgraph_skeleton.py) | ⚠️ 仅语法检查（需本地 `pip install langgraph`） |
| **Day 6** | 多模态看图/读文档格式检查 | [`day6_multimodal_check.py`](code/vibecoding-9days/day6_multimodal_check.py) | ✅ 已实测 |
| **Day 7** | Agent 循环与步数上限 | [`day7_agent_loop.py`](code/vibecoding-9days/day7_agent_loop.py) | ✅ 已实测 |
| **Day 8** | 本地 HTTP 服务发布（最小版） | [`day8_publish_server.py`](code/vibecoding-9days/day8_publish_server.py) | ✅ 已实测 |
| **Day 9** | 3 个可展示作品集复盘模板 | [`day9_作品集模板.md`](code/vibecoding-9days/day9_作品集模板.md) | 模板 |

### 快速运行（以 Day 1 为例）

```bash
git clone https://github.com/Connorig/ai-agent-7days-code.git
cd ai-agent-7days-code
python3 code/vibecoding-9days/day1_prompt_template.py
```

---

## 🤝 支持与交流

如果这个仓库帮到了你，欢迎点一颗 **Star ⭐** 支持一下，也欢迎扫码关注公众号 **「初识 AI 实验室」** 第一时间追更前沿大模型实测与工程笔记！

<div align="center">
  <img src="assets/wechat_qr.png" width="180" alt="初识 AI 实验室 二维码" /><br/>
  <sub>微信扫码关注 · 后台回复 <b>【学习】</b> 免费领全套资料</sub>
</div>

---

<sub>说明：本仓库内容与示例代码均为「初识 AI 实验室」原创整理，仅用于技术学习与交流，不承诺速成或就业；API Key 请务必使用环境变量管理，切勿提交到公开仓库。</sub>
