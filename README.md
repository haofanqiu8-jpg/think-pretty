# 想得美 · Think Pretty

**先想明白，再做漂亮。**

Think Pretty 是一份中文 UI/UX 设计 Skill，适用于品牌官网、落地页、作品集、产品界面和后台系统。它引导 AI 先弄清访客想了解什么、使用者要完成什么，再解释页面怎么组织、交互如何响应，最后按需实现。

## 安装与调用

在项目目录运行以下命令，将 Skill 安装到当前项目的 Codex 环境。需要 Node.js 和 npx。

```sh
npx skills add haofanqiu8-jpg/think-pretty --skill think-pretty -a codex
```

希望所有项目都能使用时，在命令末尾加 `-g`。也可以把 [think-pretty 目录](.agents/skills/think-pretty) 完整复制到项目的 `.agents/skills/` 或用户目录 `~/.agents/skills/`。

在 Codex 对话中输入 `$think-pretty`，接着描述需求。只想看方案时可以明确说「先不写代码」。

## 它如何设计

- **理清业务。** 先查看项目和现有内容，带着建议和取舍追问影响设计的关键决定。
- **组织体验。** 展示型页面关注首屏、内容顺序与品牌记忆。操作型页面关注判断依据、操作反馈与失败恢复。同一页可以兼顾两者。
- **先描述，再实现。** 讲清用户第一眼看到什么、如何浏览或操作、哪些部分变化。优先沿用项目组件，保留需要定制的创意。

## 设计偏好

各项可以单独调整，也可以交给 AI 推荐。

| 维度 | 可选方向 |
| --- | --- |
| 探索程度 | 稳健实用、平衡创新（默认）、大胆探索 |
| 视觉风格 | 由内容、受众和品牌决定，可以指定或要求多个方向 |
| 交互与动效 | 克制、适中、丰富 |

## 轻量方案对比

需要比较方案时，可以提取现有页面结构，共用真实内容和样式，只编写不同的部分。随附脚本使用 Python 3 标准库生成单个 HTML 文件，支持并排比较、原寸查看与独立试用。仅在使用此脚本时需要 Python 3。

[Skill 主文件](.agents/skills/think-pretty/SKILL.md) · [组件与动效选型](.agents/skills/think-pretty/references/component-catalog.md) · [HTML 对比用法](.agents/skills/think-pretty/references/compare.md)

## 许可

本项目采用 [MIT 许可证](LICENSE)。引用的第三方组件、示例和素材遵循各自的许可。
