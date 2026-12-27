---
name: recommended-reading-list
description: "Generate a curated supplementary reading list from a syllabus using Consensus academic search. Hard requirement: before parsing, web search, analysis, or document creation, verify that a callable Consensus scholarly search tool is attached to the current conversation; if unavailable, stop and help the user add @Consensus. Never replace the required Consensus paper searches with web search or model knowledge. Use for uploaded syllabi, course outlines, curricula, supplementary readings, recent course research, or requests to update a syllabus with papers. Produces an editable Word reading list with verified Consensus links, plain-language summaries, discussion questions, and a search audit log."
---

# Recommended Reading List Generator

> **STOP:** Do not parse the syllabus, search the web, analyze papers, or generate a document until the Phase 0 Consensus preflight passes.

## Phase 0: Consensus Preflight — Hard Stop

This gate takes precedence over every other instruction in this skill.

### Availability test

Inspect the tools callable in the current conversation. Consensus is available only when a tool whose name or description identifies it as the **Consensus scholarly paper search** is present and callable. Also note whether `create_thread` and `get_thread` are callable, because Phase 2 uses them when they are. Their absence doesn't fail this test.

These do **not** prove availability:

- The user attached this `SKILL.md` or `.skill` file.
- Consensus is installed or authorized elsewhere in ChatGPT.
- The user says Consensus has been installed.
- The conversation merely mentions `@Consensus`.

### If Consensus is unavailable

The only permitted actions are checking available tools, invoking ChatGPT's plugin-install request control when it can resolve Consensus, and telling the user how to add it. Do **not** parse the syllabus, search the web, use model knowledge to recommend papers, or create a document.

Send this message, then **end the turn**:

> Consensus is required to find and verify the research articles in this reading list so the workflow can reduce citation errors and hallucinations. Please install and authorize Consensus, then add it to this conversation using the **+** button in the message bar or by tagging `@Consensus`. Once it is attached, say **“Continue.”**

If ChatGPT exposes a plugin-install request control that can resolve Consensus, use it before sending the message. When the user says “Continue,” repeat the availability test; do not rely on their confirmation alone.

### If Consensus is available

Proceed to Phase 1. After parsing and user confirmation, the first external research action must be a Consensus Thread or search. Never use web search or model knowledge as a substitute for paper discovery.

## Overview

This skill takes a course syllabus (PDF, DOCX, or text) and produces a professional Word document containing a curated reading list of recent peer-reviewed research. It uses the Consensus scholarly research tools to find papers that map to each course topic. The output includes clickable links to each paper on Consensus, a one-sentence plain-language summary, and a thought-provoking discussion question that ties the paper back to the course's learning goals.

The instructor or student walks away with a ready-to-distribute .docx that supplements their textbook with the latest research.

## Data Integrity Principles

This skill calls an external search tool (Consensus) and builds a document from the results. The user is trusting that every paper in the final reading list actually came from Consensus in this session — not from your training data, not from a prior conversation, not hallucinated. This matters because fabricated citations in academic contexts can damage an instructor's credibility and mislead students.

To earn that trust, follow these principles throughout:

**Only use what Consensus returns.** Every paper title, author list, journal name, year, and URL in the final document must come from a Consensus search or Thread result received during this session. If you know of a great paper from your training data but Consensus didn't return it, do not include it. If you want to mention it conversationally, label it clearly: `[Not from Consensus — model knowledge]`.

**Confirm before moving on.** A Thread is not complete until its status is `idle`. A search is not complete until you've seen the results come back. Don't mark a section as "done" based on having sent the query — wait for the response, inspect the papers returned, and then proceed to the next query.

**Track your numbers.** Throughout the search phase, maintain a running tally of three separate counts:
- **Queries sent**: how many Consensus searches you executed, plus the Thread if you used one
- **Papers received**: how many total papers Consensus returned, across all searches and the papers the Thread cited
- **Papers cited**: how many papers you selected for the final document

These numbers will appear in the audit log (see Phase 4). They help the user understand coverage — for instance, if a Thread cited 24 papers and two searches added 10, the user knows you worked with a pool of ~34 candidates.

**Surface gaps, don't fill them silently.** If a search returns zero results, or fewer results than expected, tell the user. Don't quietly substitute model knowledge. A section with one paper and a note saying "Consensus returned limited results for this topic — consider broadening the search or checking manually" is far more honest than padding with fabricated entries.

## Workflow

### Phase 1: Parse the Syllabus

Read the uploaded syllabus file and extract two things:

1. **Course topics** — the ordered list of subjects/units covered (e.g., "Protein Structure", "Enzyme Kinetics", "Lipid Metabolism"). These become the sections of the reading list.
2. **Learning outcomes** — the course-level goals (e.g., "Describe the central pathways that provide living organisms with energy"). These inform the discussion questions you'll write for each paper.

If the syllabus doesn't have explicit learning outcomes, infer 3-5 from the course description and topic list.

Group closely related topics together into sections (e.g., "Protein Structure" and "Protein Function" can become one section). Aim for 6-12 sections — enough granularity to be useful, but not so many that the document feels fragmented. Present this grouping to the user and confirm before searching.

Use ChatGPT Work's interactive user-input control (commonly exposed as `request_user_input`) for confirmation. Ask a **Section plan** question with these choices:

- **Proceed as proposed (Recommended):** Research the displayed sections and learning outcomes.
- **Adjust the grouping:** Let the user add, remove, merge, split, or rename sections in free text.
- **Re-extract the syllabus:** Re-read the source because topics or outcomes appear incomplete.

If the control is unavailable, present the same options as a numbered list and wait. Do not emulate the control with Claude-specific prompt functions or code.

### Phase 2: Find Papers for Each Section

Hand the confirmed sections to the Consensus research agent as one Thread, then fill any gaps with `search`. The goal is to find papers that are recent, relevant to the topic, and ideally connected to real-world applications (food science, nutrition, health, disease — whatever the course emphasizes).

**Use Step 2C instead** if `create_thread` and `get_thread` aren't available. They appear only when the user is signed in to Consensus.

Before starting, record the confirmed sections. Phase 2 is complete only when the Thread is `idle` and every section either has papers or has had a gap-filling search, all recorded in the audit log. An intended call, web result, model-generated citation or failed call doesn't count.

- The first external research action must be a Consensus call.
- Do not use web search, browser tools, or another scholarly provider for paper discovery.

#### Step 2A: Start the Thread

Call `create_thread` with:

| Parameter | Value |
|---|---|
| `input_message` | The brief below, up to 10,000 characters |
| `effort` | `high`, so the agent can cover every section. It needs a paid Consensus plan and uses more of it than `standard`, so say so when you confirm the sections. Use `standard` if the user prefers, or if `high` is refused. |
| `filters` | `{"year_min": <current year minus 1>}`, or the range the user asked for. Add another filter only if the user asked for that limit. Filters apply to every search the agent runs. |

```
Build a supplementary reading list for <course title and level>.
Applied focus: <food science, medicine, environmental science, ...>
Learning outcomes: <list>

For each section below, recommend 2-4 papers published in <year range>. Use a
separate heading for each section, and don't repeat a paper across sections.
1. <section and the topics it covers>
2. ...

Choose papers in this order of priority:
1. Relevance to the section
2. Reviews and meta-analyses over narrow primary research
3. Higher citation counts
4. A clear link to the applied focus

For each paper, give the title, all authors, year, journal, citation count, study
design, main finding, and why it suits undergraduates. If a section has too few
good papers, say so instead of stretching.
```

Then follow these rules:
- **Use one Thread for the whole course,** not one per section.
- **Share the link.** `create_thread` returns right away with `status: "running"`. Send the user its Consensus link. A `high` run usually takes 2 to 4 minutes, and occasionally about 10.
- **Poll at the pace it sets.** Call `get_thread` with the `thread_id` and `interaction_id`. Wait `poll_after_seconds` between calls and stop after `max_wait_seconds`. If it's still running then, tell the user and offer to check again later.
- **Finish on `idle`.** Only an `idle` Thread has the full answer. Once it's idle, call `get_thread` once more with `include_trace: true` to get the steps for the audit log.
- **If the Thread fails,** start it once more. If it fails again, or the account is out of usage, tell the user and offer the search-only workflow in Step 2C.

#### Step 2B: Read the Result and Fill Gaps

Take papers from the Thread's `citations`. Each has a title, year, journal, Consensus URL, `paper_id` and supporting quotes (`snippets`). Take authors and citation counts from the answer or the References in `document`. If either is missing, look the paper up with `search`, but only for papers you'll cite. If Consensus gives only the first author, write "First author et al." Never guess.

If a section has no suitable paper, run one or two `search` calls for it, using the query tips in Step 2C. If it's still empty, leave it short and say so.

The Thread's `document` is source material, not the deliverable. Build the reading list in Phase 4 from it.

#### Step 2C: Search-only Workflow (when Threads aren't available)

For each section, craft 1-2 targeted search queries and run them using the Consensus MCP search tool. The goal is to find papers that are recent (set `year_min` to the current year minus 1), relevant to the topic, and ideally connected to real-world applications (food science, nutrition, health, disease — whatever the course emphasizes).

Before searching, record the final query plan and set `planned_queries` to its total query count. In this workflow, Phase 2 is complete only after every planned query has produced an actual Consensus response and appears in the audit log. A zero-result response counts as completed; an intended call, web result, model-generated citation, or failed call does not.

- If a Consensus call fails, follow the retry rules below. If the retry also fails, pause the workflow and tell the user which required section search remains incomplete. Do not replace it with web search or model knowledge.
- Do not write paper summaries or begin document generation until the audit log contains `planned_queries` completed Consensus responses.

Call the Consensus search tool with the required `query` parameter. Use only these supported optional filters when they improve the search:

| Parameter | Type | Purpose |
|---|---|---|
| `query` | string, required | The research topic, using specific academic terminology. |
| `year_min` | integer | Exclude papers published before this year. |
| `year_max` | integer | Exclude papers published after this year. |
| `study_types` | string array | Filter using `rct`, `meta-analysis`, `systematic review`, `literature review`, `case report`, `non-rct experimental`, `non-rct observational study`, `non-rct in vitro`, or `animal`. |
| `sjr_max` | integer | Set the maximum SCImago quartile, from `1` for Q1 through `4` for Q4. |
| `human` | boolean | Set to `true` for human-only evidence. |
| `sample_size_min` | integer | Exclude studies below a minimum sample size. |
| `medical_mode` | boolean | Set to `true` for clinical, medical, or evidence-based medicine topics. |
| `exclude_preprints` | boolean | Set to `true` when only peer-reviewed papers should be returned. |
| `duration_min` | integer | Minimum study duration in days. |
| `duration_max` | integer | Maximum study duration in days. |
| `month_min`, `month_max` | integer | Publication month, 1 to 12. Use with `year_min` and `year_max`. |
| `page_size` | integer | Results per search. Defaults to 20, capped by the user's plan. |

Translate a user-specified publication window into `year_min` and `year_max`, adding `month_min` and `month_max` when the user gives months. Record every filter exactly as sent.

**Query design tips:**
- Include the core topic plus an applied angle. For example, for a biochemistry course with a nutrition focus, don't just search "enzyme kinetics" — search "enzyme kinetics food processing applications" or "enzyme kinetics nutrition digestion".
- If the course has an obvious applied domain (food science, medicine, environmental science, etc.), weave that into every query. This surfaces papers that bridge theory and application, which makes for much better supplementary reading.
- Keep queries to 4-8 words. Overly long queries dilute relevance.

**Example queries for a Biochemistry & Nutrition course:**

| Section | Query |
|---------|-------|
| Nucleic Acids | `nucleic acid structure function food safety` |
| Amino Acids | `amino acid nutrition metabolism health` |
| Protein Structure & Function | `protein structure function food science` |
| Enzyme Function & Kinetics | `enzyme kinetics food processing applications` |
| Lipids & Membranes | `lipids biological membranes lipoproteins nutrition` |
| Carbohydrate Metabolism | `carbohydrate metabolism glycolysis nutrition` |
| Citric Acid Cycle & Oxidative Phosphorylation | `citric acid cycle oxidative phosphorylation energy` |
| Lipid Metabolism | `lipid metabolism fatty acid oxidation dietary` |
| Energy Metabolism in Disease | `energy metabolism diabetes insulin resistance` |
| Nitrogen Metabolism | `nitrogen metabolism urea cycle amino acid catabolism` |

**Rate limiting and sequential execution:** The Consensus search tool has a rate limit of one query per second. Run searches one at a time — send a query, wait for the response, process the results, then run `sleep 1` before sending the next query. Do not batch multiple Consensus searches into a single message or run them in parallel; they will be rate-limited and fail. This sequential approach also naturally ensures you confirm each result before moving on.

**Handling search failures:** If a Consensus search fails (timeout, error, empty response when results were expected):
1. Wait 3 seconds, then retry the same query once.
2. If the retry also fails, log the failure (section name, query, error), pause the workflow, and ask whether the user wants to retry later or revise the query. Do not move on as if the required search completed.
3. If you hit 3 consecutive failures across any queries, stop searching and alert the user — Consensus may be experiencing issues. Share what you've collected so far and ask how they'd like to proceed.
4. Never silently skip a failed search. Every failure must be noted in the audit log.

**After each search, record what you got.** For each query, note: the query string, how many papers were returned, and which papers (if any) you're selecting. This is the raw material for the audit log.

**Tool constraints to be aware of:** Detect the result cap from the actual Consensus responses rather than assuming a fixed plan tier. Record both papers found and papers shown/returned when the response provides both numbers. Only the papers actually returned are citable. Report any detected cap so the user can distinguish thin literature from limited tool coverage.

#### Step 2D: Select the Papers (both routes)

**Paper selection criteria** (in priority order):
1. Relevance to the course topic
2. Review papers and meta-analyses over narrow primary research (reviews give students a broader entry point)
3. Higher citation counts (signals quality and influence)
4. Clear connection to the course's applied domain

Select 1-3 papers per section from what Consensus returned, aiming for 15-25 papers total in the final document.

Before Phase 3, verify the audit log. With a Thread, it must show the Thread as `idle` and a gap-filling search for every section without papers. In the search-only workflow, it must contain `planned_queries` completed Consensus responses. Set `consensus_searches_complete = true` only after this check. If it fails, return to the incomplete step rather than continuing.

### Phase 3: Write Summaries and Discussion Questions

Do not begin this phase unless `consensus_searches_complete = true`. Every selected paper must be traceable to a logged Consensus response from the current conversation.

For each selected paper, write two things. Base your summaries only on information present in the Consensus results (title, abstract, metadata, quotes, and what the Thread says about the paper). If they don't provide enough context for a meaningful summary, say so briefly rather than inventing details.

**One-sentence summary:** A plain-language sentence that captures what the paper found or reviewed, written for an undergraduate audience. Avoid jargon where possible; if a technical term is necessary, define it in parentheses. The summary should make a student think "I want to read this."

Good: "This review maps how different diets — Mediterranean, Nordic, and vegetarian — reshape the types of fat molecules circulating in your blood, with implications for heart disease risk."

Bad: "This paper reviews lipidomic profiles across dietary interventions and their cardiometabolic implications." (Too jargon-heavy for undergrads.)

**Discussion question:** A thought-provoking question that connects the paper's findings back to one of the course's learning outcomes. The question should push students beyond recall — ask them to apply, analyze, or evaluate. Frame it as something an instructor might pose in class or on an assignment.

Good: "If dietary fat quality can reshape your lipoprotein lipidome, what does this suggest about the biochemical basis for dietary guidelines recommending unsaturated over saturated fats?"

Bad: "What did the authors find?" (Too simple — just recall.)

### Phase 4: Generate the .docx Document

Do not generate the document unless `consensus_searches_complete = true` and the audit log contains the Thread, if used, and every Consensus query.

Use ChatGPT's built-in **documents workflow** to create an editable `.docx`. Invoke and follow the available document-creation skill or workflow, including its render-and-verify process. Do not install a document library, run the former bundled JavaScript generator, or hard-code internal paths.

Build the document with:

- A title block containing the course title, optional subtitle, generation date, and publication-year range.
- A short introduction explaining that the readings were selected from Consensus results returned in the current conversation.
- A clearly styled **Course Learning Outcomes** section.
- Numbered papers organized beneath the confirmed topic-section headings.
- For every paper: a clickable title linked to its full Consensus URL, authors, journal, publication year, plain-language summary, and discussion question.
- A final **Search Audit Log** containing the Thread's Consensus link, effort, and papers retrieved and included (if you used one), and each section, query, filters, papers found, papers shown/returned, papers selected, status, failures, detected result caps, and summary counts.

Use a clean academic design with readable headings, consistent spacing, real numbered-list formatting, and tables that fit within page margins. Render the completed `.docx` to page images and inspect every page for overflow, clipping, broken links, awkward page breaks, orphaned headings, or excessive whitespace. Correct any problems and repeat validation until the document is visually sound.

### Phase 5: Deliver to User

Name the file after the course when possible (for example, `Biochemistry-Supplementary-Reading-List.docx`) and make it available through ChatGPT's file-delivery workflow.

Along with the link, include a brief **audit summary** in your chat message. Apply the same sourcing and attribution standards here as in the document — your chat message is part of the deliverable. Format it something like:

> **Search summary:** Ran one Consensus Thread across 10 topic sections ([view it in Consensus](link)), plus 2 searches to fill gaps. Consensus returned 34 papers total. Selected 18 for the final reading list. Detected result cap: [state the cap only if the responses established one]. No failures.
>
> **Sections with limited results:** "Nitrogen Metabolism" returned only 1 relevant paper. You may want to supplement this section manually.
>
> **Failures:** None (or list any that occurred with the query and error).

If any searches failed, any sections had zero results, or any model knowledge was used for any reason, surface those facts here. The goal is full transparency — the user should never have to wonder "did this actually come from Consensus?"

## Important Notes

- **Year range:** Default to papers from the last 1-2 years. If the user asks for a wider range, adjust `year_min` in the Thread's `filters` and in any searches.
- **Consensus result limits:** Detect and report the actual result cap from the responses. Do not infer the user's plan from an assumed fixed number. A search returns 20 papers unless you set `page_size`, so 20 isn't a plan limit.
- **Non-English syllabi:** The skill works with any language — extract topics and search in English (Consensus indexes English-language papers), but note in the document if the course is taught in another language.
- **Multiple file types:** The syllabus might be a PDF, DOCX, image, or pasted text. Use ChatGPT Work's built-in PDF, document, text, or vision workflow appropriate to the source format.
