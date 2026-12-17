# Think Pretty

English · [简体中文](README.zh-CN.md)

**Think through the experience. Then make it beautiful.**

Think Pretty is a multilingual UI/UX skill for AI coding agents. It helps you decide what visitors should see, understand or accomplish before the agent builds a website, portfolio, app or dashboard.

## Install in Codex

Run this command from your project directory with Node.js and npx installed.

```sh
npx skills add haofanqiu8-jpg/think-pretty --skill think-pretty -a codex
```

For a one-command global install, run

```sh
npx -y skills add haofanqiu8-jpg/think-pretty --skill think-pretty -a codex -g -y
```

For a manual install, copy the entire [think-pretty folder](.agents/skills/think-pretty) into `.agents/skills/` in your project or `~/.agents/skills/` for all projects.

Start a prompt with `$think-pretty` and describe what you need. To review the design before any code changes, ask for a proposal only.

## Choose the language

Use your preferred language in the conversation. Specify a different language or region for the interface when needed. Otherwise, the skill follows the existing product locale, then your conversation language.

Reviewers can compare designs in their own language without changing the prototypes. The viewer includes ten sets of control labels and accepts custom translations for any other language.

## How it works

1. **Clarify the goal.** The agent checks existing content and code, then asks about decisions that change the experience. It explains its recommendation and the trade-offs.
2. **Design for the audience.** A portfolio may need a memorable sequence of work. An approval screen needs clear consequences and a way to recover. A single page can do both.
3. **Describe the interaction.** Before editing, the agent explains the layout, behavior and feedback. It looks for reusable components and identifies where custom design matters.

## Find reusable work

The agent starts with the intended experience and checks what the project already provides. The guides help it choose specific components, explain trade-offs and identify what needs custom work.

| Guide | When to use it |
| --- | --- |
| [Components](.agents/skills/think-pretty/references/components.md) | Choosing controls, sorting items, comparing records or browsing galleries |
| [Motion](.agents/skills/think-pretty/references/motion.md) | Tracking state changes, gestures or a sequence tied to scrolling |
| [Creative direction](.agents/skills/think-pretty/references/creative.md) | Exploring typography, visual storytelling, image comparison or 3D |

## Set your preferences

Adjust any one dimension or let the agent recommend a combination.

| Dimension | Choices |
| --- | --- |
| Exploration | Familiar, Balanced (default), Experimental |
| Visual style | Guided by content, audience and brand. Specify a direction or ask for alternatives. |
| Interaction and motion | Minimal, Moderate, Expressive |

## Compare designs

The optional [comparison tool](.agents/skills/think-pretty/references/compare.md) reuses one page structure and real content. Define only what changes. It generates a single interactive HTML file with side-by-side and actual-size views. Only this step requires Python 3, with no third-party packages.

[Skill instructions](.agents/skills/think-pretty/SKILL.md) · [Design preferences](.agents/skills/think-pretty/references/inspiration.md)

## License

[MIT](LICENSE). Third-party components, examples and assets retain their own licenses.
