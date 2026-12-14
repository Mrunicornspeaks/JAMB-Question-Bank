# JAMB question bank — 8,558 draft records

Extracted past-question candidates for 10 subjects. These are unverified drafts, not a validated teaching-bot database.

## Expansion status — 14 December 2026

The request is **1,000 additional questions per existing subject**, or 10,000 additions. **420 records have been added, leaving 9,580 additions.** They include 79 English records, 97 in the first recovery batch, 25 in the manual recovery batch and 219 Mathematics practice adaptations. Commerce has no additions.

| Subject | Current drafts | Cumulative additions | Requested final total |
| --- | ---: | ---: | ---: |
| [Mathematics](data/mathematics/) | 980 | 243 | 1737 |
| [Biology](data/biology/) | 955 | 32 | 1923 |
| [Physics](data/physics/) | 847 | 5 | 1842 |
| [Chemistry](data/chemistry/) | 872 | 7 | 1865 |
| [Government](data/government/) | 990 | 27 | 1963 |
| [Economics](data/economics/) | 928 | 24 | 1904 |
| [Commerce](data/commerce/) | 476 | 0 | 1476 |
| [Principles of Accounts](data/accounts/) | 460 | 2 | 1458 |
| [Christian Religious Studies](data/crs/) | 971 | 1 | 1970 |
| [Use of English](data/english/) | 1079 | 79 | 2000 |
| **Total** | **8,558** | **420** | **18,138** |

[Expansion progress, checks and exclusions](research/expansion_progress_2026_11_24.json)

The [14 December Mathematics batch](data/mathematics/github_sources_2026_12_14.md) adds 175 solved practice questions. Another 31 existing Mathematics drafts were repaired under their original IDs. The [13 December Mathematics batch](data/mathematics/github_sources_2026_12_13.md) includes 44 worked answers. Its source labels are unconfirmed. The November expansion report above is historical.

## Download and import

Use **Code → Download ZIP** for the complete repository, or open a CSV/JSON file and select **Download raw file**.

Follow the [complete import manifest](data/manifest.json). Choose JSON or CSV and load every listed part for each subject. Do not import both formats as separate questions. Original files retain their original counts; additions are in separate dated files. Deduplicate by id.

## Quality status

Review status varies by record. See the [latest worked questions](reviewed/questions-16.csv) and the [Mathematics repair log](reviewed/mathematics-repairs-16.csv). Questions and year labels come from third-party compilations and have not been authenticated against original JAMB papers. Structural and duplicate checks do not prove educational accuracy or semantic uniqueness.

The November batch of 25 records was manually recovered from source PDF page images and checked against both original and previously added subject records. One repaired Economics candidate was excluded as a near duplicate. The batch adds 9 Mathematics, 6 Biology, 5 Economics, 3 Physics and 2 Chemistry records. Source-page links and transcription changes are recorded. These remain drafts: source wording errors are documented, subject review is still required, answers and explanations are null, and approved_for_bot is false. Earlier batches still require visual and subject review.

The earlier 79 English additions require comprehension passages available from their external PDF links. Passage text is not embedded in that batch. Other subject records may require diagram, table, notation or context review; consult their quality reports.

Known issues in the original English batch include mismatched options in JAMB-ENG-1990-087, trailing passage-header text in JAMB-ENG-1986-100, and a suspicious source number in JAMB-ENG-1986-005. This expansion does not repair those existing records. [Original English notes](data/english/NOTES.md)

## Sources and reuse

Credit: **LarnEDU**. [Publisher terms](https://www.larnedu.com/jamb-past-practice-questions/) permit credited sharing and prohibit direct or indirect monetisation. Exam-body and third-party passage rights have not been independently verified. This repository does not grant an unrestricted licence and is not cleared for a paid or ad-supported bot.

More reusable sources are needed to complete the expansion. [Literature, IRS, Computer Studies and Hausa research](research/literature_irs_computer_hausa_sources.json) contains source findings, not question additions.
