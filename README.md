# Generative AI Use-Case Brief
### AI-Assisted Generation of Practice Questions for Teaching Support

**Department:** Faculty of Computers and Artificial Intelligence (Teaching Assistants)  
**Prepared by:** Mennatallah Mohamed Salama, Teaching Assistant  |  **Programme:** ITI, Exploring Generative AI Tools  |  **Date:** November 2026

Teaching assistants spend a large share of their week writing practice material. This brief proposes a **human-in-the-loop** workflow in which a large language model (LLM) drafts quiz and section questions from lecture content, and a TA reviews every item before students see it. It covers the problem, why generative AI fits, what could go wrong, and which data must never leave the institution.

## 1. The Problem

Every term, TAs must produce weekly section sheets, quizzes and revision questions for several courses (e.g., Data Structures, Databases, Machine Learning) and for hundreds of students. This creates four concrete problems:

- **Time:** writing and checking questions takes an estimated 4-6 hours per course per week, i.e. 60-80 hours per term (*illustrative estimate; replace with your own figures*).
- **Limited variety:** question banks get reused, so old answers circulate among students and weaker students get no extra practice at easier levels.
- **Inconsistent quality:** difficulty and style differ from one TA to another and from one term to the next.
- **Little formative practice:** because preparation is slow, students rarely get enough low-stakes questions to practise on.

## 2. Why Generative AI Fits

Modern LLMs are built on the **transformer** architecture. Self-attention lets the model use the full context of a lecture outline and generate new, coherent text that follows an instruction. This matches the task closely:

- **Context-aware generation:** it can write questions directly from lecture slides, learning objectives or a topic list.
- **Controllable output:** we can ask for a given difficulty (Bloom's taxonomy level), format (MCQ, short answer, code tracing, debugging) and language (Arabic or English).
- **Useful extras:** plausible distractors for MCQs, step-by-step model answers and short explanations for students.
- **Why not traditional tools?** A static question bank cannot create new items. Template or parameter-based generators only change numbers, and rule-based systems cannot read lecture content.

**Proposed workflow:** (1) the TA provides the lecture outline and learning objectives, which are non-sensitive; (2) a standard prompt template is filled in; (3) the model drafts N questions with answers; (4) the TA reviews them against a checklist (correctness, syllabus match, difficulty, clarity); (5) only approved items enter the question bank; (6) the TA records time saved and error rate.

**Success metrics (pilot):** at least 50% reduction in preparation time; share of generated questions accepted after review; number of factual errors caught per 100 questions; student feedback on practice quality.

## 3. What Could Go Wrong

| Risk | Example | Mitigation |
|---|---|---|
| Hallucination | Wrong 'correct' answer or a broken code example | Mandatory TA review; run all generated code; second-TA check for exam-level items |
| Syllabus mismatch | Questions on topics not yet taught or at the wrong level | Give the model the outline and level; reject out-of-scope items |
| Bias / language quality | Culturally narrow scenarios; weak Arabic phrasing | Review wording; use neutral scenarios; native-speaker check |
| Over-reliance | TAs stop thinking critically about assessment design | AI drafts only; TA owns final content; periodic manual authoring |
| Academic integrity | Students use the same tools to answer practice questions | Keep graded work in-person or oral; use AI for formative practice only |
| Copyright / licensing | Pasting textbook chapters or paid material into a tool | Use only own slides and open or licensed content |
| Data leakage | Confidential material entered in a public chatbot | See Section 4: approved tools, anonymization, clear rules |

## 4. Data That Must Never Leave the Institution

Any text typed into an external AI service may be stored, reviewed or used for training, depending on the provider. The following categories must therefore **never** be sent to an external tool:

| Category | Examples |
|---|---|
| Assessment material | Actual exam and quiz questions, model answers, rubrics and unreleased question banks |
| Student personal data | Names, student IDs, national IDs, emails, phone numbers, grades, attendance |
| Student work | Code, reports and graduation projects; academic-integrity case files |
| Research and IP | Unpublished papers, thesis drafts, datasets, grant proposals |
| Internal and security data | Contracts, staff evaluations, LMS credentials, API keys, system configurations |

**Allowed as input:** the public syllabus, slides intended for students (subject to licensing), and generic topic descriptions.

**Safeguards:** (a) use only institution-approved tools with training on user data switched off; (b) anonymize or remove personal data before any prompt; (c) for anything sensitive, use a self-hosted open-source model on faculty servers; (d) publish a short acceptable-use policy and train TAs on it; (e) keep a log of AI-assisted items; (f) comply with Egypt's Personal Data Protection Law No. 151 of 2020.

## Recommendation

Run a **four-week pilot** in one course. Generate questions with the template in `prompts/`, review them with the checklist, and compare preparation time and error rates against the manual process. If the results hold, extend the workflow to other courses under the data rules in Section 4. The model assists; the TA stays accountable for every question students receive.

---
*A PDF version of this brief is available in [`GenAI_UseCase_Brief.pdf`](GenAI_UseCase_Brief.pdf).*
