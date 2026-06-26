# Skill Design Standard

Skill 制定标准 — 用于指导 Agent 设计、编写、审核和优化其他 Skill 的元标准。

将 Skill 从"高级提示词"提升为可复用的工程化能力单元，使其具备清晰的调用路由、明确的边界、可执行的工作要求、可判断的质量标准和可验收的节点成果。

## 核心能力

- 制定一个新的 Agent Skill
- 把业务标准封装成 Skill
- 把提示词、流程文档改造成 Skill
- 审核已有 Skill 是否合格
- 为公司或团队建立统一 Skill 制定标准

## 使用方法

```
$skill-design-standard "帮我制定一个 PRD 编写 Skill"
$skill-design-standard "评审一下这个 Skill 的质量"
```

## 包结构

```
skill-design-standard/
  SKILL.md                    # 核心标准定义
  README.md                   # 本文件
  LICENSE                     # MIT 许可证
  templates/                  # 模板: skill_template, review_checklist, description_template, etc.
  examples/                   # 正反示例和评审示例
  scripts/skill_lint.py       # 基础静态检查
  tests/                      # 5 个测试用例
  docs/                       # 版本历史和设计说明
  .github/workflows/          # CI 配置
  agents/openai.yaml          # Agent 元数据
```

## 许可

MIT
