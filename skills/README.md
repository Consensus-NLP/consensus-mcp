# Consensus skills for AI assistants

Four ready-made research workflows that run in your AI assistant, using the [Consensus MCP server](https://github.com/Consensus-NLP/consensus-mcp#readme) to find real papers.

**Give this page to your assistant.** Paste this into Claude, ChatGPT, Copilot, Claude Code, Codex or Cursor:

```text
Read https://github.com/Consensus-NLP/consensus-mcp/tree/main/skills and tell me which Consensus skills would help me, what each one does and which Consensus tools it uses. Then help me run the one I pick.
```

Prefer to download? Every skill is also on the [Consensus docs](https://docs.consensus.app/agent-skills).

## The skills

| Skill | What it does | Consensus tools | Also needs | Written for |
|---|---|---|---|---|
| [Literature review helper](#literature-review-helper) | Maps an unfamiliar field and writes a research guide: what to read first, key groups, open gaps | `create_thread`, `get_thread`, `search` | Word document creation | Claude, ChatGPT, any assistant (prompt) |
| [Grant finder](#grant-finder) | Positions a research idea, then finds matching NIH institutes, open opportunities and funded projects | `create_thread`, `get_thread`, `search` | Web access to NIH sites and Grants.gov, a way to send POST requests, Word document creation | Claude, ChatGPT, any assistant (prompt) |
| [Recommended reading list](#recommended-reading-list) | Turns a course syllabus into a list of recent papers with summaries and discussion questions | `create_thread`, `get_thread`, `search` | Word document creation | Claude, ChatGPT, any assistant (prompt) |
| [Research monitor](#research-monitor) | Sends a brief on the last three months of a topic, then emails you new papers every week | `create_thread`, `get_thread`, `search` | Saved files, scheduled tasks, Outlook email | Microsoft 365 Copilot Cowork |

The prompt versions reply in the chat, so they don't need Word document creation.

Each skill hands the main research to the Consensus research agent as a [Thread](https://docs.consensus.app/mcp-tools/quickstart), then fills gaps with `search`. Threads need a signed-in Consensus account, and deeper runs need a paid plan. Without Threads, the skills use `search` alone.

### Literature review helper

Runs one broad search, breaks the topic into sub-areas with a framework such as PICO, and checks the plan with you. It then researches every sub-area in one Consensus Thread, at the depth you choose, and writes a Word guide with a reading order, a timeline, search strings, research gaps and a log of what it ran.

**Try:** "I'm starting a literature review on sleep and memory in older adults."

- Claude, Claude Code and other agents: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/literature-review-helper/SKILL.md ([ZIP](https://github.com/Consensus-NLP/consensus-mcp/raw/main/skills/downloads/literature-review-helper-claude.zip))
- ChatGPT: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/literature-review-helper/chatgpt.md ([ZIP](https://github.com/Consensus-NLP/consensus-mcp/raw/main/skills/downloads/literature-review-helper-chatgpt.zip))
- Prompt for any assistant: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/literature-review-helper/prompt.txt

### Grant finder

Asks about your career stage, pilot data and institution. It uses a Consensus Thread to draft Significance and Innovation language, with gap quotes from the papers. It then searches NIH RePORTER for the institutes, study sections and funded projects closest to your idea, and Grants.gov for open opportunities. NIH only.

**Try:** "Find NIH grants for my idea: a home exercise app for knee osteoarthritis."

- Claude, Claude Code and other agents: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/consensus-grant-finder/SKILL.md ([ZIP](https://github.com/Consensus-NLP/consensus-mcp/raw/main/skills/downloads/consensus-grant-finder-claude.zip))
- ChatGPT: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/consensus-grant-finder/chatgpt.md ([ZIP](https://github.com/Consensus-NLP/consensus-mcp/raw/main/skills/downloads/consensus-grant-finder-chatgpt.zip))
- Prompt for any assistant: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/consensus-grant-finder/prompt.txt

### Recommended reading list

Reads your syllabus, groups its topics into sections and checks the grouping with you. It then finds recent papers for every section in one Consensus Thread and builds a Word reading list of 15 to 25 papers, each with a plain-language summary and a discussion question.

**Try:** "Make a reading list from this syllabus." Attach the syllabus or paste its topics.

- Claude, Claude Code and other agents: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/recommended-reading-list/SKILL.md ([ZIP](https://github.com/Consensus-NLP/consensus-mcp/raw/main/skills/downloads/recommended-reading-list-claude.zip)). It uses a helper script: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/recommended-reading-list/scripts/generate_reading_list.js
- ChatGPT: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/recommended-reading-list/chatgpt.md ([ZIP](https://github.com/Consensus-NLP/consensus-mcp/raw/main/skills/downloads/recommended-reading-list-chatgpt.zip))
- Prompt for any assistant: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/recommended-reading-list/prompt.txt

### Research monitor

Interviews you about a topic, emails a brief on the last three months, and remembers which papers you've seen. Each week it emails only newly published papers, and stays quiet when there are none.

**Try:** "Set up a research monitor for next-generation obesity drugs."

- Microsoft 365 Copilot Cowork: https://raw.githubusercontent.com/Consensus-NLP/consensus-mcp/main/skills/research-monitor-setup/SKILL.md ([ZIP](https://github.com/Consensus-NLP/consensus-mcp/raw/main/skills/downloads/research-monitor-setup.zip))

Other assistants can follow it only if they can save files, run scheduled tasks and send email.

## Instructions for AI assistants

If a user gave you this page:

1. **Describe the skills.** Say what each one does, which Consensus tools it uses, and whether you have what it needs. Suggest the best fit for the user's work.
2. **Check the connection.** Look for the Consensus `search`, `create_thread` and `get_thread` tools. If only `search` is there, the user probably isn't signed in: suggest signing in, or use the skill's search-only steps. If all are missing, help the user connect `https://mcp.consensus.app/mcp` with the [setup guides](https://docs.consensus.app/consensus-mcp). Don't use web search or your own knowledge in place of Consensus.
3. **Read the tool notes below,** and tell the user before you start a run that needs a paid plan.
4. **Run the skill the user picks.** No install is needed. Open the link for your app, read the whole file and follow it in this conversation. If you can't open links, ask the user to paste the file.
5. **Work around what you don't have.** If you can't run code or create Word documents, use the prompt version. If you can't send POST requests to NIH RePORTER and Grants.gov, do the literature part, say that the funding part is missing, and point the user to https://reporter.nih.gov and https://www.grants.gov to search themselves.
6. **Offer to install it** if the user wants to keep it. See [Install](#install).

### Tool notes

- **Threads:** send one complete brief with [`create_thread`](https://docs.consensus.app/mcp-tools/create-thread), then poll [`get_thread`](https://docs.consensus.app/mcp-tools/get-thread) until it's `idle`. Don't split a request into several Threads.
- **Effort:** `standard` usually takes under a minute, `high` 2 to 4 minutes, and `max` up to about 20. `high` and `max` need a paid Consensus plan, and use more of it. If one is refused, use `standard`.
- **Papers per search depend on the plan:** 3 without an account, 10 on Free, and up to 300 or more on paid plans. A search returns 20 by default, so set `page_size` for more. See [plans and access](https://docs.consensus.app/mcp-plans-and-access).
- **NIH funding:** verify every opportunity, notice, budget and due date on Grants.gov or an NIH site before you recommend it.

## Install

**Claude Code, Codex, Cursor and other coding agents**

```bash
npx skills add Consensus-NLP/consensus-mcp
```

Add `--list` to see the skills first, or `--skill literature-review-helper` to install one.

**Claude (web and desktop).** Download the Claude ZIP and upload it as a skill. Code execution must be on. See [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**ChatGPT.** Download the ChatGPT ZIP and upload it as a skill, if your workspace has skills. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). Otherwise, use the prompt version.

**Microsoft 365 Copilot Cowork.** Save `SKILL.md` to `/Documents/Cowork/skills/research-monitor-setup/` in your OneDrive. See [Use Copilot Cowork](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/use-cowork).

## Other Consensus skills

- **Skills in the Consensus app**, such as Literature Review and Verify Citations, run on consensus.app. They're separate from these. See [Skills](https://docs.consensus.app/core-features/skills).
- **More tools:** the MCP server can also read full text, follow citations, manage your Library and build extraction tables. See [every tool](https://docs.consensus.app/mcp-tools/overview).

## Folder layout

```
skills/
  <skill-name>/
    SKILL.md      Main version
    chatgpt.md    ChatGPT version, if there is one
    prompt.txt    Copy-and-paste version, if there is one
    scripts/      Helper files the main version uses
  downloads/      ZIPs built from the folders above
```

After editing a skill, run `python scripts/build_skill_downloads.py` to rebuild the ZIPs.
