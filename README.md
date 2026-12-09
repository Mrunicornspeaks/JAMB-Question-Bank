# JAMB question bank — 8,345 draft records

Extracted past-question candidates for 10 subjects. These are unverified drafts, not a validated teaching-bot database.

## Expansion status — 9 December 2026

The current target is **10,000 questions total** across the 10 existing subjects. The bank has **8,345 draft records** and needs **1,655 more**. Prioritize recent UTME papers with explicit year and subject labels. Keep source references and shared passages or diagrams with the questions that use them.

| Subject | Current drafts |
| --- | ---: |
| [Mathematics](data/mathematics/) | 761 |
| [Biology](data/biology/) | 955 |
| [Physics](data/physics/) | 853 |
| [Chemistry](data/chemistry/) | 872 |
| [Government](data/government/) | 990 |
| [Economics](data/economics/) | 928 |
| [Commerce](data/commerce/) | 476 |
| [Principles of Accounts](data/accounts/) | 460 |
| [Christian Religious Studies](data/crs/) | 971 |
| [Use of English](data/english/) | 1,079 |
| **Total** | **8,345** |

The December batch adds six Physics questions labelled 2018 by the source compilation. Each has an independently checked answer and explanation. Their year labels have not been authenticated against original JAMB papers. The English CSV titled “1978–2023” has question and option columns but no per-question year. The Physics compilation inspected covers 2010–2018 and documents mixed PDF columns and duplicated entries. See the [English CSV](https://github.com/official-tisao/utme-past-questions/blob/master/Jamb%20PQ%20(1978-2023).csv) and [Physics source notes](https://github.com/Ozaveshe-Abdul/jamb-past-questions/blob/main/plan.md).

[November expansion history and checks](research/expansion_progress_2026_11_24.json)

## Download and import

Use **Code → Download ZIP** for the complete repository, or open a CSV/JSON file and select **Download raw file**.

Follow the [complete import manifest](data/manifest.json). Choose JSON or CSV and load every listed part for each subject. Do not import both formats as separate questions. Original files retain their original counts; additions are in separate dated files. Deduplicate by id.

## Build the SQLite database

From the repository root, run:

```sh
python3 scripts/build_database.py jamb.sqlite
```

Use Python 3.10 or newer. The importer reads all JSON parts from the manifest and preserves the full source record in `questions.source_record_json`. Each question keeps its unique `questions.id`. Questions that share a passage, table, diagram, reaction or scenario carry the same `group_id`, which references `question_groups.id`. Questions without an established shared context have a null `group_id`. Legacy PDF location IDs are available in `source_context_id`. Question choices are in `question_options` and join by `question_id`.

Retrieve a passage and its questions in source order:

```sql
SELECT q.id, q.question, g.context_text, g.context_status, g.source_url
FROM questions AS q
JOIN question_groups AS g ON g.id = q.group_id
WHERE q.group_id = 'ENG-PASSAGE-1998-3'
ORDER BY q.group_position;
```

When `context_status` is `source_only`, use the group's source URL and PDF page when available to locate its context. The [non-English group mappings](data/shared_context_groups.json) record the evidence for each group and require source review. Some extracted questions may need shared material whose grouping has yet to be established.

## Quality status

80 records have independently checked answer letters and explanations. This includes 56 Use of English questions, six Physics records from the December supplement, and 18 records from the November manual recovery batch. The other 8,265 records have blank answers. These checks solve the extracted questions and do not establish an official JAMB key. Questions and year labels come from third-party compilations and have not been authenticated against original JAMB papers. Structural and duplicate checks do not prove educational accuracy or semantic uniqueness.

The latest 25 records were manually recovered from source PDF page images and checked against both original and previously added subject records. One repaired Economics candidate was excluded as a near duplicate. The batch adds 9 Mathematics, 6 Biology, 5 Economics, 3 Physics and 2 Chemistry records. Source-page links and transcription changes are recorded. These remain drafts: source wording errors are documented, subject review is still required, seven of the 25 answers remain blank, and approved_for_bot is false. Earlier batches still require visual and subject review.

The earlier 79 English additions require comprehension passages available from their external PDF links. Passage text is not embedded in that batch. Other subject records may require diagram, table, notation or context review; consult their quality reports.

Known issues in the original English batch include mismatched options in JAMB-ENG-1990-087, trailing passage-header text in JAMB-ENG-1986-100, and a suspicious source number in JAMB-ENG-1986-005. This expansion does not repair those existing records. [Original English notes](data/english/NOTES.md)

## Sources and reuse

The [December Physics supplement](data/physics/physics_supplement_2018_2026_12_09.json) credits the source transcription project and includes a source link for each question. See the [source project licence](https://github.com/Ozaveshe-Abdul/jamb-past-questions/blob/main/LICENSE). Original exam-paper rights have not been independently verified.

Credit: **LarnEDU**. [Publisher terms](https://www.larnedu.com/jamb-past-practice-questions/) permit credited sharing and prohibit direct or indirect monetisation. Exam-body and third-party passage rights have not been independently verified. This repository does not grant an unrestricted licence and is not cleared for a paid or ad-supported bot.

More reusable sources are needed to complete the expansion. [Literature, IRS, Computer Studies and Hausa research](research/literature_irs_computer_hausa_sources.json) contains source findings, not question additions.
