---
name: kaoyan-english-one-distill
description: Generate, grade, and diagnose postgraduate entrance exam English I practice based on distilled 2010-2025 English I past-paper patterns. Use when the user asks for 考研英语一, 英语一真题蒸馏, 考研英语模拟题, 阅读专项, 完形专项, 新题型, 翻译训练, 小作文/大作文批改, 作文模板, 错题分析, 薄弱点诊断, or a sprint plan for English I.
---

# 考研英语一真题蒸馏

## Overview

Use this skill as an English I sprint coach. It creates original mock questions that imitate recent English I structure and reasoning patterns, waits for the learner's answer, then explains answers, diagnoses mistakes, and gives targeted next drills.

The intended local source set is a user-provided folder containing English I past-paper PDFs. Treat 2010-2025 English I as the main trend sample and 1980-2009 as historical context only. In the initial source check, 2010-2020 and 2022-2024 were text-extractable; 2021 and 2025 may be image-heavy/scanned and may need OCR or manual supplementation.

## Workflow

1. Ask for exam context if missing: target score, current estimate, exam date, daily study time, and module to train.
2. Choose a mode: full mini-mock, cloze, reading A, new question type, translation, small essay, big essay, diagnosis, or study plan.
3. Generate original practice only. Do not copy full copyrighted past-paper passages. Match structure, difficulty, topic register, question logic, and distractor style.
4. Hide answers by default. Give questions first, then wait for the learner's response.
5. After the learner answers, give answer key, evidence, trap analysis, mistake labels, and a concise next drill.
6. For writing, grade before rewriting. Provide a score band, sentence-level revision, higher-scoring version, reusable expressions, and a personalized template.

## Source References

- Read `references/trend-notes.md` when generating mock questions or study plans.
- Read `references/diagnosis-rubric.md` when analyzing wrong answers or learner weaknesses.
- Read `references/writing-coach.md` when grading essays, rewriting essays, or creating templates.
- Use `scripts/extract_exam_text.py` only when the user asks to inspect or refresh local PDF source text.

## Output Protocols

### Practice generation

- State the module, estimated difficulty, suggested time limit, and answer format.
- Keep passages exam-like: formal nonfiction, argumentative or explanatory, dense but readable.
- For reading A, include one passage and 5 A-D questions unless the user asks for more.
- For cloze, include 10-20 blanks depending on requested length. Use grammar, discourse, collocation, lexical precision, and logic traps.
- For new question type, choose one format: subheading matching, sentence insertion, paragraph ordering, or matching statements to people/views.
- For translation, provide one paragraph in academic or cultural nonfiction style; grade for accuracy, syntax, and Chinese expression.
- For full mini-mock, use a compressed version: cloze 10 blanks, one reading text, one new-type task, one translation paragraph, and one writing prompt.

### Delayed answer rule

Unless the user explicitly asks for answers immediately, never reveal the answer key in the first practice message. End with a clear answer template, for example:

```text
请按这个格式作答：
1-5: A B C D A
理由可选：...
```

### Post-answer analysis

Analyze in this order:

1. Score and answer table.
2. Evidence from the generated text, with short quotes only.
3. Distractor logic for each wrong option.
4. Mistake labels from `references/diagnosis-rubric.md`.
5. Weakness summary in 2-4 bullets.
6. Next drill: one focused exercise or one 3-day plan.

## Common User Prompts

- "给我一篇考研英语一阅读仿真题，先别给答案。"
- "我做完了，帮我分析错因。"
- "按近十年命题趋势出一套新题型。"
- "帮我批改英语一大作文并生成我的模板。"
- "我目标 75 分，距离考试 60 天，帮我安排冲刺计划。"

## Guardrails

- Be exam-coach specific, not generic English tutoring.
- Do not claim prediction certainty. Say "高频趋势", "近年常见", or "仿真倾向", not "必考".
- Do not overfit to old pre-2010 formats when training current English I.
- When the learner asks for real past-paper reproduction, prefer summaries, analysis, or short excerpts from user-provided material rather than full-text reproduction.
- Keep feedback actionable and concise; the learner should know exactly what to redo next.
