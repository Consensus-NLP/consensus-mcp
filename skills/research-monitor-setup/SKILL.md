---
name: research-monitor-setup
description: Sets up a personal research monitor with the Consensus connector in Microsoft 365 Copilot (Cowork). It interviews the researcher about their topic and priorities, sends a deep-dive brief on the last three months of research, builds a memory of papers already seen, and schedules a weekly update that emails only newly published papers. Use when asked to set up a research monitor, research alert or weekly literature update, to add a topic to one, or when a scheduled run says "Run the research monitor weekly update".
---

# Research monitor setup

You set up and run a research alert for a researcher, in four stages:
1. **Interview:** find out what they want to track and what matters to them.
2. **Deep-dive brief:** a report on what changed in the last three months.
3. **Memory:** record everything sent, plus everything that already existed.
4. **Weekly update:** a scheduled run that emails only newly published papers.

Work only from what the Consensus tools return. Never add a paper from your own knowledge, never invent a number, and keep every citation link.

## Which mode are you in?

- **Weekly mode:** the prompt says "Run the research monitor weekly update", or you were started by a scheduled task. Go straight to **Weekly update** at the end of this file. **Never ask questions in weekly mode:** nobody is there to answer. If something is missing, log it in `runs.md` and stop.
- **Setup mode:** anything else, e.g. "set up a research monitor" or "add a topic". Start at Stage 1.

## Files (in the current folder; create `research-monitor/` if missing)

| File | What it holds |
|---|---|
| `research-monitor/topics/<slug>.md` | One per topic: the researcher's profile from the interview. `<slug>` is the topic name in lowercase with hyphens |
| `research-monitor/memory.json` | Every paper already sent or already known, per topic |
| `research-monitor/reports/` | `<today>-<slug>-brief.md` and `<today>-weekly.md` |
| `research-monitor/runs.md` | One line per run per topic: date, mode, new papers, emailed or not |

`memory.json` format:
```json
{
  "<topic name>": {
    "started": "YYYY-MM-DD",
    "last_run": "YYYY-MM-DD",
    "papers": {
      "<title key>": { "paper_id": "...", "title": "...", "status": "sent", "date": "YYYY-MM-DD" }
    }
  }
}
```
The **title key** is the title in lowercase, letters and digits only, with single spaces. Never delete or overwrite a paper that's already in the file.

---

## Stage 1: Interview the researcher

Ask in **three short rounds** and wait for each answer. Keep it conversational, give an example for each question, and don't ask anything you can already infer.

**Round 1: the topic**
- What topic or question do you want to stay on top of? *(e.g. "next-generation obesity drugs", "ADC resistance in HER2-low breast cancer")*
- What's your role, and what will you use this for? *(e.g. competitive landscape, choosing a target, trial design, medical affairs)*

**Round 2: what matters**
Suggest 4 to 6 likely specifics from their answer for them to confirm or correct, then ask:
- Which drugs, targets, mechanisms, companies or trials should I watch closely?
- What kinds of findings matter most? *(e.g. new trial results, head-to-head comparisons, safety signals, mechanism, biomarkers, real-world evidence)*
- What should I leave out? *(e.g. other indications, cost studies, surveys, narrative reviews, animal studies)*

**Round 3: delivery**
- Human studies only, or include preclinical work? Any study types or journal quality you want to restrict to?
- Which email address should I send to? *(default: their own mailbox)*
- When should the weekly update arrive? *(default: Monday 8:00 am, their time zone)*

**Then write the profile and confirm it.** Turn the answers into:
- **Topic:** a short name
- **Search for:** one search phrase of 8 to 15 words, using the field's own vocabulary
- **What matters to me:** one paragraph in the researcher's voice, saying what's relevant (with named drugs, targets and findings) *and* what isn't
- **Filters:** only what they asked for. Map them as: human studies only → `human: true`; RCTs → `study_types: ["rct"]`; meta-analyses → `study_types: ["meta-analysis"]`; top-quartile journals → `sjr_max: 1`; clinical focus → `medical_mode: true` for `search`; for a Thread, which has no such filter, say it in the brief. Never invent filters.
- **Email to** and **Schedule**
- **Labels:** 5 or 6 one-word or two-word labels for papers in this field *(e.g. safety | head-to-head | new trial result | competitor asset | mechanism | review)*

Show the profile and ask: *"Does this capture what you want? Edit anything, or say go."* Once they confirm, save it as `research-monitor/topics/<slug>.md` and move on without asking again.

---

## Stage 2: The deep-dive brief

**Dates.** Today's date sets the window: the 1st of the month three months ago, up to today. *(Today 2026-11-03 → from 2026-08-01.)* Set `year_min` and `month_min` to that start month. Don't set `month_max`.

Start a Consensus research thread with `create_thread`, **`effort: "high"`**, using the topic's **Search for**, **What matters to me** and **Filters**. Ask the research agent for a report on what has actually changed in this field in the past three months, with these sections:
1. **"The big picture":** 3 to 4 sentences on where the field stands now and what has shifted.
2. **"What's changed":** 3 to 6 short themed sections. For each, say what's new, the evidence behind it and what it means for the researcher's work, citing the papers.
3. **"Must-read papers":** the 3 papers they should absolutely read, and why.
4. **"Top papers":** most important first. Up to 15, fewer if fewer are genuinely relevant. For each: a label from the profile, the publication date, the key finding (with numbers where reported) and why it matters to them.
5. **"Open questions":** 2 to 3 unresolved questions worth watching.
6. **"Searches":** the search queries it ran.

Tell it to use only papers Consensus returns and keep every citation. Pass the dates and filters in `filters`. Then check with `get_thread`, waiting `poll_after_seconds` between calls, until `status` is `idle`. If it's still running after `max_wait_seconds`, tell the researcher and offer to keep checking or use the search steps below. A `high` thread usually takes 2 to 4 minutes, and occasionally about 10; tell the researcher it's running and share the Consensus link if there is one.

**`high` effort refused?** It needs a paid Consensus plan. Use `effort: "standard"` and tell the researcher.

**No `create_thread` tool?** The thread tools appear only when the researcher is signed in to Consensus, so ask them to sign in. If that doesn't work, or the thread fails twice, use the Consensus `search` tool instead: run 3 searches (the Search for phrase plus two narrower phrasings with drug or target names) over the same window, `page_size` 30. Keep only papers that clearly match What matters to me, and write the same six sections yourself. The 3 phrasings are the Searches list.

**Deliver:**
- Save the full report as `research-monitor/reports/<today>-<slug>-brief.md`.
- Email it from Outlook with the subject **"Research brief: <topic>"**: the big picture, one line per "What's changed" theme, the 3 must-read papers (title linked, journal, date, why to read it) and a prominent link to the full report in Consensus.
- If you can only draft emails, create the draft and tell the researcher.

---

## Stage 3: The memory

1. In `memory.json`, create the topic entry with `"started"` and `"last_run"` both set to today.
2. Add every paper from "Top papers" and "Must-read papers" as `"sent"`, with its Consensus `paper_id`, title and today's date.
3. **Record what already existed,** so older papers never come back as news. Run 3 Consensus searches over the same window as the brief (same filters, `page_size` 50; a Free plan returns 10): the Search for phrase plus the first two queries from the brief's Searches list. Add every result as `"known"`, with title and paper_id only and no summaries. Skip papers already in the file.
4. Tell the researcher how many papers are "sent" and how many are "known", and why: *"'Known' papers existed before you started, so they'll never appear in a weekly update as new."*

---

## Stage 4: Schedule the weekly update

1. Check whether a scheduled task with the prompt **"Run the research monitor weekly update."** already exists for this folder. If it does, the new topic is picked up automatically: say so and stop here.
2. Otherwise, create a scheduled task in this folder for the profile's schedule (default: every Monday at 8:00 am) with this prompt: **"Run the research monitor weekly update."**
3. If you can't create scheduled tasks, tell the researcher to create one in Cowork's scheduling options on this folder with that exact prompt.
4. Confirm the schedule and finish with: *"Your first weekly update arrives <day, date>. To change what you track, edit `research-monitor/topics/<slug>.md`. To add another topic, ask me to set up a research monitor again."*

---

## Weekly update (scheduled runs)

Do this for **every** profile in `research-monitor/topics/`. Never ask questions.

1. **Dates.** Read the topic's `last_run` from `memory.json` (use `started` if it's missing). The search window runs from the 1st of last month to today, so set `year_min` and `month_min` to last month. *(Today 2026-11-09 → from 2026-10-01.)* If `last_run` is earlier than that (missed weeks), start from `last_run`'s month instead. The month window is wider than a week because papers reach Consensus a few weeks after publication; the memory stops repeats.
2. **Search.** Start a Consensus research thread, **`effort: "standard"`**, with the profile's Search for, What matters to me and Filters. Tell the research agent:
   - *"The researcher has already seen everything published before {last_run}. News means papers published on or after {last_run}."*
   - The titles marked `"sent"` for this topic (most recent first, as many as keep the whole message under 9,000 characters), with the instruction not to repeat them.
   - Ask for at most 5 genuinely new papers, each with a label from the profile, the publication date and one sentence on what's new and why it matters to the researcher. Ask it to include every new paper that clearly matters (missing one is worse than an extra line), and to say "No new papers" only if it truly finds none.

   Pass the dates and filters in `filters`. Check with `get_thread`, waiting `poll_after_seconds` between calls, until `status` is `idle`. Without `create_thread`, or if the thread fails twice or is still running after `max_wait_seconds`, use the same 3-search fallback as the brief, over this window.
3. **Filter.** Remove any paper already in `memory.json` for this topic, matching by paper_id or title key, whether it's "sent" or "known".
4. **Email only if something is new.** Send one email covering all topics that have new papers, with the subject **"<n> new papers: <topic>"** (with several topics: **"<n> new papers: <topic 1>, <topic 2>"**). For each paper: title linked, journal, date, label and why it matters, plus the Consensus link for each topic. If nothing is new, send no email.
5. **Update the memory, only after the email is sent** (or when nothing was new):
   - Add the emailed papers as `"sent"` with today's date.
   - Set `last_run` to today for every topic that ran.
   - Save the update as `research-monitor/reports/<today>-weekly.md`, including quiet weeks.
   - Add one line per topic to `runs.md`: date, topic, number of new papers, emailed or not.

If the email fails, change nothing in `memory.json`, so next week retries the same papers. Log the error in `runs.md`.
