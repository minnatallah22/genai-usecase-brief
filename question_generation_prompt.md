# Prompt Template: Practice Question Generation

> Use only non-sensitive input (public syllabus, student-facing slides, learning objectives).
> Never paste real exam questions, model answers, or any student data.

## Template

```
You are assisting a university teaching assistant in a Computer Science course.

Course: {course_name}
Topic: {topic}
Learning objectives: {objectives}
Student level: {level, e.g. second-year undergraduate}
Source material (lecture outline only): {outline}

Task: write {N} practice questions.
- Format: {MCQ with 4 options | short answer | code tracing | debugging}
- Difficulty mix: {e.g. 40% easy, 40% medium, 20% hard} (Bloom's levels: remember, apply, analyse)
- Language: {English | Arabic}

For each question provide: the question, the correct answer, a short explanation,
and (for MCQ) a reason why each distractor is wrong.
Use only the topics in the outline. If something is not covered, say so instead of guessing.
```

## Example (filled in)

```
Course: Data Structures
Topic: Binary search trees
Learning objectives: insert, search, delete; time complexity
Student level: second-year undergraduate
Source material: BST definition, insertion, search, deletion cases, O(h) complexity
Task: write 5 MCQs, 40% easy / 40% medium / 20% hard, in English.
```

## TA Review Checklist (tick every item before approving a question)

- [ ] The correct answer is actually correct (code was executed where relevant)
- [ ] The question is covered by the syllabus and taught material
- [ ] Difficulty matches the intended level
- [ ] Wording is clear, unambiguous and free of cultural bias
- [ ] Distractors are plausible but clearly wrong
- [ ] No copyrighted or confidential text is included
- [ ] The question is not a near-duplicate of one in the existing bank
