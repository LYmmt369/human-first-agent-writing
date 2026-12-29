# Human-First Agent Writing

A practical, auditable workflow for research, drafting, editing, and fact-checking with AI agents.

The project favors concrete language, visible uncertainty, source-aware claims, and a final human-voice edit. It does not promise automatic quality, hidden browsing, or real parallel execution when the host does not provide those capabilities.

Current version: 1.2.0. [简体中文 README](README.md)

## Try it in 30 seconds

To try it in a browser without cloning locally, [run Human-First Agent Writing online](https://socialistic.ai/en/skill/human-first-agent-writing-5bbeae?utm_source=github&utm_medium=readme&utm_campaign=20261220-trendy-video-script-tools&utm_content=hyperlink) (no API key or local setup required).

For local use, open [the demo](examples/30-second-demo.md), copy the prompt, and give it to an agent host that supports custom skills. Or start directly:

```text
[Chief] Write a competitor analysis for small-team founders. First list the facts that need checking, then give a draft with clear trade-offs; no empty industry jargon.
```

## Roles

| Role | Job |
|---|---|
| Chief | Plans the task, coordinates roles, final review |
| Researcher | Gathers context and sources |
| Writer | Drafts |
| Editor | Removes template language, applies the Human Voice protocol |
| Fact-Checker | Verifies claims against sources |
| Archivist | Connects prior material |

Three ways to use it: let Chief coordinate (complex tasks), call a role directly with `[@researcher]` / `[@writer]` / `[@editor]` / `[@fact-checker]` (single steps), or tag a category with `[task:research]` / `[task:writing]` / `[task:editing]` / `[task:fact-check]`.

The current name is `human-first-agent-writing`; the old `ai-agent-team` invocation remains accepted for compatibility.

## Install

```bash
cd ~/.claude/skills
git clone https://github.com/LYmmt369/human-first-agent-writing.git
ls human-first-agent-writing/SKILL.md
```

This project is a workflow prompt. It does not provide search, browsing, or concurrency by itself; available capabilities depend on your agent host.

## Human Voice protocol

- Name the reader, the situation, and the decision before choosing a tone.
- Separate facts, judgments, and recommendations; mark unsourced claims as speculation.
- Delete empty openings, three-part boilerplate, and evidence-free "professional" phrasing.
- Keep real hesitation, trade-offs, and counterexamples.
- Never invent personal experience, emotions, or facts to sound human.

## Before you publish: AI-content labeling

Sounding human is a writing-quality goal; labeling AI-generated content is a publishing obligation. They are separate, and one does not replace the other.

Since 2025-09-01, China's measures on labeling AI-generated and synthetic content require explicit or implicit labels when such content is published. Platforms such as Douyin, WeChat Channels, and Xiaohongshu provide AI-generation declaration options on the publish page, and missing declarations can lead to platform-added notices or reduced distribution. YouTube and TikTok require disclosure of realistic AI-generated content.

When you publish work produced with this skill, use the platform's declaration entry honestly and check the platform's current rules before posting. This project does not provide ways to evade labeling, bypass platform detection, or pass AI output off as human original work. The final labeling decision and responsibility rest with the publisher; this section is a compliance reminder, not legal advice.

## Related project

[viral-content-generator](https://github.com/LYmmt369/viral-content-generator) covers turning source material into drafts, precise revision, and platform publishing. This project covers the general multi-role writing workflow and the Human Voice protocol. Both take the same compliance line: present declaration options honestly and recommend labeling by the rules.

## License

MIT. See [LICENSE](LICENSE). Issues: https://github.com/LYmmt369/human-first-agent-writing/issues
