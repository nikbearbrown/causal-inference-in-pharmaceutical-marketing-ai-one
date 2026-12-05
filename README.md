# Causal Inference in Pharmaceutical Marketing (AI Plus One)

## About the book

This compact rough first draft teaches analysts to audit causal claims about professional outreach before a marketing team changes policy. You will define an estimand, diagnose why a comparison fails, and compute what missing outcomes leave unresolved. It assumes introductory probability, regression, and study design. All facilities, outreach, and records are invented; nothing here estimates prescribing, patient outcomes, or product effects.

## Start reading

Open [Define the effect before counting](chapters/01-define-the-effect.md) or use the [complete chapter index](chapters/README.md). The editable edition is Markdown; no live site is included.

## Chapter guide

**Part I: Define the comparison.**

1. [Define the effect before counting](chapters/01-define-the-effect.md): Separate the assigned rollout from the materials delivered.
2. [Trace the paths into the comparison](chapters/02-trace-the-paths.md): Find baseline confounding and diagnose selection induced by conditioning on access.

**Part II: Design and challenge the comparison.**

3. [Audit what the rollout assigned](chapters/03-audit-the-rollout.md): Check timing, policy versions, balance, and assignment-level inference.
4. [Bound the missing outcomes](chapters/04-bound-missing-outcomes.md): Test whether favorable interpretations survive missing follow-up.

## How to teach or study it

In a proposed two-session practicum, learners define the claim before drawing the graph, then audit the rollout and missingness before writing their verdict. Use the [worksheet](teaching/worksheet.md), [separate key](teaching/instructor-key.md), and [reproduction instructions](checks/README.md). Have learners commit to the denominator and write a first answer independently before auditing AI suggestions.

## What's in this repo

| Resource | Link | Coverage | Status |
| --- | --- | --- | --- |
| Manuscript | [Chapters](chapters/README.md) | 4 chapters | Compact rough draft |
| Exercises and assessment | [Worksheet](teaching/worksheet.md) | 4 assessment tasks; one caps the conclusion | Draft, examples checked |
| Answer key | [Instructor key](teaching/instructor-key.md) | All 4 tasks | Draft; open practice, not blind assessment |
| Diagram | [Causal paths](chapters/02-trace-the-paths.md) | 2 text diagrams | Original |
| Code and data | [Check files](checks/README.md) | 1 standard-library script; 2 fabricated CSV tables | Reproduced locally |
| Slides, quizzes, videos | None found | None | Not found |
| Web and downloads | None in editable tree | Review proofs distributed separately | No live site |

## Credits, license, and corrections

This AI-assisted manuscript is original and awaits expert review. The [AI Plus One planning blueprint](https://github.com/nikbearbrown/ai-plus-one-paper/blob/f9f44a39bd8ee70d678664f4d2f7dbfda9231732/book-queue/editorial-blueprints/54-causal-inference-in-pharmaceutical-marketing-ai-one.md) informs the sequence; no source prose, code, artwork or records are reproduced. No reuse license is supplied. Send the draft owner the file name, quoted claim, and a reproducible correction.
