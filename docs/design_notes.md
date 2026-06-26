# 设计说明

## 1. 为什么这个 Skill 是元标准

本 Skill 不直接生产业务内容，而是用于规范其他 Skill 的设计、评审和优化。

它的核心不是“告诉 Agent 更多知识”，而是给 Agent 一个稳定的工作约束框架。

## 2. 核心设计思想

1. Skill 不是提示词；
2. description 是路由器；
3. SKILL.md 是规则层；
4. templates 是产出稳定器；
5. examples 是风格和质量参照；
6. scripts 是功能稳定器；
7. tests 是回归门禁；
8. docs 是版本和设计说明。

## 3. 适合团队使用的方式

建议把本 Skill 放入全局 skills 目录，用于：

- 新建 Skill 前的设计标准；
- 已有 Skill 的质量审查；
- Codex / Claude Code / OpenCode 的 Skill 包规范；
- 公司内部 Agent 工作流标准化。

## 4. 后续可扩展方向

- 增加不同类型 Skill 的模板：写作型、评审型、编码型、知识抽取型；
- 增加自动 lint 规则；
- 增加批量评审脚本；
- 增加团队 Skill registry；
- 增加版本发布检查流程。
