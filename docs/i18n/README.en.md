# Kaoyan English I Past-Paper Distillation Skill (`kaoyan-english-one-distill`)

> 🌐 **Languages**: [简体中文](../../README.md) | **English** | [日本語](./README.ja.md) | [한국어](./README.ko.md)

A Codex skill tailored for China's National Postgraduate Entrance Examination **English I (考研英语一)**. Built on distilled 2010–2025 past-paper trends, it acts as an interactive sprint coach that generates original exam-style practice, withholds answers until the learner responds, diagnoses mistake patterns with structured rubric tags, grades and rewrites essays with personalized slot-based templates, and builds score-targeted study plans.

---

## Key Features

- **Full-Section Original Simulation**: Generates original mock practice across all English I sections—Cloze (Use of English), Reading Comprehension Part A, New Question Types (Part B), English-to-Chinese Translation, Small & Big Essays, plus compressed Full Mini-Mocks—without copying copyrighted past-paper passages verbatim.
- **Delayed-Answer Coaching Protocol**: Presents questions, suggested time limits, and a structured answer sheet first; withholds the answer key and explanations by default until the learner submits their responses.
- **Structured Mistake Diagnosis**: Evaluates wrong answers using 30 granular diagnostic tags across 5 modules (defined in [`references/diagnosis-rubric.md`](../../references/diagnosis-rubric.md)), pinpointing weaknesses and recommending targeted next drills or 3-day mini-plans.
- **Essay Grading & Anti-Rigid Templates**: Grades Small and Big Essays before rewriting—delivering an estimated score band, core bottleneck summary, categorized sentence-level revisions, an intent-preserving high-scoring rewrite, 5–8 reusable expressions, and a variable-slot personalized template.
- **Score-Stratified Sprint Planning**: Adapts training priorities to the learner's target score (`< 55`, `55–70`, `70+`) and remaining days (`< 30 days` high-ROI sprint heuristics).
- **Local Past-Paper PDF Inspection Utility**: Includes [`scripts/extract_exam_text.py`](../../scripts/extract_exam_text.py) to check text extractability across local English I past-paper PDFs and flag scanned years that require OCR.

---

## Supported Training Modes & Exam Blueprint

Distilled from **2010–2025** English I papers as the active trend sample (treating 1980–2009 solely as historical background; see [`references/trend-notes.md`](../../references/trend-notes.md)):

| Module | Full Exam Weight | Skill Drill Defaults & Focus |
| :--- | :--- | :--- |
| **Cloze (Use of English)** | 10 pts (20 blanks, A–D) | 10 blanks (short drill) or 20 blanks (full drill); tests discourse connectors, collocations, prepositions, reference tracking, semantic fit, and formal register |
| **Reading Part A** | 40 pts (4 texts × 5 Qs) | 450–650 word formal nonfiction essay + 5 A–D questions; tests main idea, author attitude, paragraph inference, example function, lexical meaning in context, paraphrase detail, and contrast logic |
| **New Question Type (Part B)** | 10 pts | Subheading matching, paragraph ordering, sentence insertion, or matching statements to people/views |
| **Translation** | 10 pts | 120–180 word dense academic/cultural/humanities prose (EN → ZH); evaluates clause backbone, modifier attachment, abstract noun handling, and natural Chinese restructuring |
| **Writing (Small + Big Essay)** | 30 pts | Small essay (letters, notices, recommendations, suggestions, apologies, etc.) + Big essay (160–220 words on picture/chart/commentary prompts) |
| **Full Mini-Mock** | Compressed set | 10-blank Cloze + 1 Reading Part A text + 1 New Question Type task + 1 Translation paragraph + 1 Writing prompt |

Topic clusters mirror authentic English I prose registers: **Society & Institutions**, **Economy & Work**, **Technology & Media**, **Culture & Humanities**, **Science & Behavior**, and **Environment & Public Life**.

---

## Coaching Workflow & Mistake Rubric

### Interactive 6-Step Loop

1. **Context Collection**: Gathers target score, current estimated score, exam date, daily study time, and target module if not yet specified.
2. **Mode Selection**: Selects single-module drill, full mini-mock, essay grading, mistake diagnosis, or sprint plan.
3. **Original Practice Generation**: States module, estimated difficulty, suggested time limit, and reply format—hiding answers by default.
4. **Post-Answer 6-Step Analysis**:
   - Score & answer key table
   - Short verbatim evidence quotes from the passage
   - Distractor trap logic for every wrong option
   - 1–3 primary mistake tags from [`references/diagnosis-rubric.md`](../../references/diagnosis-rubric.md)
   - Concise weakness summary (2–4 bullets)
   - Focused next exercise or 3-day targeted drill plan

### Mistake Diagnosis Tag System

Defined in [`references/diagnosis-rubric.md`](../../references/diagnosis-rubric.md):

- **Reading Part A**: `定位偏移` (Location drift), `同义替换失败` (Paraphrase miss), `偷换概念` (Concept shift), `过度推断` (Over-inference), `态度误判` (Attitude misread), `转折忽略` (Contrast marker ignored), `例证功能误判` (Example function misread), `绝对化陷阱` (Absolute wording trap)
- **Cloze**: `逻辑连接错误` (Connector logic error), `搭配不自然` (Unnatural collocation), `语义场不匹配` (Semantic field mismatch), `上下文回指失败` (Anaphora/reference miss), `语法框架错误` (Grammatical frame error)
- **New Question Type**: `段落功能误判` (Paragraph role misread), `线索词机械匹配` (Mechanical keyword matching), `指代链断裂` (Broken reference chain), `顺序关系误判` (Sequence logic error)
- **Translation**: `主干未抓住` (Missed clause backbone), `修饰关系错位` (Misattached modifiers), `抽象名词硬译` (Stiff abstract-noun translation), `增删失衡` (Omission/addition imbalance), `中文不成句` (Unnatural Chinese phrasing)
- **Writing**: `审题偏移` (Off-prompt), `结构松散` (Loose organization), `论证空泛` (Underdeveloped argument), `句法单一` (Monotonous syntax), `词汇低效` (Vague/Chinglish vocabulary), `模板痕迹重` (Heavy rote-template feel), `语法稳定性不足` (Grammatical instability)

---

## Installation

Clone this repository and copy the directory into your local Codex skills folder:

```bash
git clone https://github.com/zhenghuiyu06/kaoyan-english-one-distill.git
cp -R kaoyan-english-one-distill ~/.codex/skills/
```

If you already have the folder locally:

```bash
cp -R kaoyan-english-one-distill ~/.codex/skills/
```

Restart Codex to load and trigger the skill.

---

## Example Prompts

**1. Reading Part A Drill (Delayed Answers)**

```text
用考研英语一蒸馏 skill 给我生成一篇阅读专项训练，先不要给答案。
```
*(Generate a Kaoyan English I Reading Part A drill using the skill, and hold the answers until I respond.)*

**2. Post-Answer Mistake Diagnosis & Next Drill**

```text
我做完了，1-5: B A D C B，帮我分析错因，并给下一轮训练建议。
```
*(I've finished: 1-5: B A D C B. Analyze my mistake types and suggest the next round of training.)*

**3. New Question Type Simulation**

```text
按近十年命题趋势出一套新题型。
```
*(Create a New Question Type drill based on the past decade's English I trends.)*

**4. Essay Grading & Personalized Template**

```text
帮我批改英语一大作文并生成我的模板。
```
*(Grade my English I Big Essay, rewrite it for a higher band, and generate a personalized template.)*

**5. Sprint Study Plan**

```text
我目标 75 分，距离考试 60 天，帮我安排冲刺计划。
```
*(My target score is 75 and the exam is 60 days away—build a sprint study plan for me.)*

---

## Local Past-Paper PDF Inspection

If you maintain your own folder of local English I past-paper PDFs (whose filenames include the year such as `2024年`, `英语一`, and `真题`), you can use [`scripts/extract_exam_text.py`](../../scripts/extract_exam_text.py) to check whether each PDF's text layer is extractable.

### Prerequisites

Install `pypdf` for Python 3:

```bash
pip install pypdf
```

### Check Extractability

```bash
python3 scripts/extract_exam_text.py ~/Documents/exam-papers/english-one --start-year 2010 --end-year 2025
```

### Export Extracted Text (Optional)

```bash
python3 scripts/extract_exam_text.py ~/Documents/exam-papers/english-one \
  --start-year 2010 \
  --end-year 2025 \
  --min-chars 1000 \
  --out ./extracted-text
```

- **CLI Arguments**:
  - `root`: Root directory containing English I PDF files (searched recursively).
  - `--start-year`: Start year filter (default: `2010`).
  - `--end-year`: End year filter (default: `2025`).
  - `--min-chars`: Minimum extracted character count before flagging `needs-ocr` (default: `1000`).
  - `--out`: Optional output folder to save `<year>-paper.txt` or `<year>-analysis.txt` (when `解析` appears in the filename).
- **Note**: Scanned or image-heavy PDFs (flagged as `needs-ocr`, such as certain 2021 or 2025 distributions) should be processed with OCR before detailed local text analysis.

---

## Repository Structure

```text
kaoyan-english-one-distill/
├── README.md                       # Primary documentation (Simplified Chinese)
├── SKILL.md                        # Core skill definition, workflow, output protocols & guardrails
├── agents/
│   └── openai.yaml                 # Codex / agent UI metadata (display name, description, default prompt)
├── references/
│   ├── diagnosis-rubric.md         # 30 mistake diagnosis tags & standardized feedback templates
│   ├── trend-notes.md              # 2010–2025 English I blueprint, topic clusters, reasoning & plan heuristics
│   └── writing-coach.md            # Small/Big essay grading dimensions, expression pools & slot templates
└── scripts/
    └── extract_exam_text.py        # Local past-paper PDF text extractability checker & exporter (pypdf)
```
