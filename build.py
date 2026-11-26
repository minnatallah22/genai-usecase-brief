from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, ListFlowable, ListItem
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm

NAVY = colors.HexColor("#1F3A5F"); LIGHT = colors.HexColor("#EEF3F9"); GREY = colors.HexColor("#555555")

TITLE = "Generative AI Use-Case Brief"
SUBTITLE = "AI-Assisted Generation of Practice Questions for Teaching Support"
META = ("<b>Department:</b> Faculty of Computers and Artificial Intelligence (Teaching Assistants)<br/>"
        "<b>Prepared by:</b> Mennatallah Mohamed Salama, Teaching Assistant &nbsp;|&nbsp; <b>Programme:</b> ITI, Exploring Generative AI Tools &nbsp;|&nbsp; <b>Date:</b> November 2026")
INTRO = ("Teaching assistants spend a large share of their week writing practice material. This brief proposes a "
         "<b>human-in-the-loop</b> workflow in which a large language model (LLM) drafts quiz and section questions from "
         "lecture content, and a TA reviews every item before students see it. It covers the problem, why generative AI fits, "
         "what could go wrong, and which data must never leave the institution.")

S1 = ("1. The Problem", [
 ("p", "Every term, TAs must produce weekly section sheets, quizzes and revision questions for several courses "
       "(e.g., Data Structures, Databases, Machine Learning) and for hundreds of students. This creates four concrete problems:"),
 ("b", ["<b>Time:</b> writing and checking questions takes an estimated 4-6 hours per course per week, i.e. 60-80 hours per term "
        "(<i>illustrative estimate; replace with your own figures</i>).",
        "<b>Limited variety:</b> question banks get reused, so old answers circulate among students and weaker students get no extra practice at easier levels.",
        "<b>Inconsistent quality:</b> difficulty and style differ from one TA to another and from one term to the next.",
        "<b>Little formative practice:</b> because preparation is slow, students rarely get enough low-stakes questions to practise on."]),
])

S2 = ("2. Why Generative AI Fits", [
 ("p", "Modern LLMs are built on the <b>transformer</b> architecture. Self-attention lets the model use the full context of a lecture "
       "outline and generate new, coherent text that follows an instruction. This matches the task closely:"),
 ("b", ["<b>Context-aware generation:</b> it can write questions directly from lecture slides, learning objectives or a topic list.",
        "<b>Controllable output:</b> we can ask for a given difficulty (Bloom's taxonomy level), format (MCQ, short answer, code tracing, debugging) and language (Arabic or English).",
        "<b>Useful extras:</b> plausible distractors for MCQs, step-by-step model answers and short explanations for students.",
        "<b>Why not traditional tools?</b> A static question bank cannot create new items. Template or parameter-based generators only change numbers, and rule-based systems cannot read lecture content."]),
 ("p", "<b>Proposed workflow:</b> (1) the TA provides the lecture outline and learning objectives, which are non-sensitive; "
       "(2) a standard prompt template is filled in; (3) the model drafts N questions with answers; "
       "(4) the TA reviews them against a checklist (correctness, syllabus match, difficulty, clarity); "
       "(5) only approved items enter the question bank; (6) the TA records time saved and error rate."),
 ("p", "<b>Success metrics (pilot):</b> at least 50% reduction in preparation time; share of generated questions accepted after review; "
       "number of factual errors caught per 100 questions; student feedback on practice quality."),
])

S3 = ("3. What Could Go Wrong", [
 ("t", [["Risk", "Example", "Mitigation"],
  ["Hallucination", "Wrong 'correct' answer or a broken code example", "Mandatory TA review; run all generated code; second-TA check for exam-level items"],
  ["Syllabus mismatch", "Questions on topics not yet taught or at the wrong level", "Give the model the outline and level; reject out-of-scope items"],
  ["Bias / language quality", "Culturally narrow scenarios; weak Arabic phrasing", "Review wording; use neutral scenarios; native-speaker check"],
  ["Over-reliance", "TAs stop thinking critically about assessment design", "AI drafts only; TA owns final content; periodic manual authoring"],
  ["Academic integrity", "Students use the same tools to answer practice questions", "Keep graded work in-person or oral; use AI for formative practice only"],
  ["Copyright / licensing", "Pasting textbook chapters or paid material into a tool", "Use only own slides and open or licensed content"],
  ["Data leakage", "Confidential material entered in a public chatbot", "See Section 4: approved tools, anonymization, clear rules"]]),
])

S4 = ("4. Data That Must Never Leave the Institution", [
 ("p", "Any text typed into an external AI service may be stored, reviewed or used for training, depending on the provider. "
       "The following categories must therefore <b>never</b> be sent to an external tool:"),
 ("t", [["Category", "Examples"],
  ["Assessment material", "Actual exam and quiz questions, model answers, rubrics and unreleased question banks"],
  ["Student personal data", "Names, student IDs, national IDs, emails, phone numbers, grades, attendance"],
  ["Student work", "Code, reports and graduation projects; academic-integrity case files"],
  ["Research and IP", "Unpublished papers, thesis drafts, datasets, grant proposals"],
  ["Internal and security data", "Contracts, staff evaluations, LMS credentials, API keys, system configurations"]]),
 ("p", "<b>Allowed as input:</b> the public syllabus, slides intended for students (subject to licensing), and generic topic descriptions."),
 ("p", "<b>Safeguards:</b> (a) use only institution-approved tools with training on user data switched off; "
       "(b) anonymize or remove personal data before any prompt; (c) for anything sensitive, use a self-hosted open-source model on faculty servers; "
       "(d) publish a short acceptable-use policy and train TAs on it; (e) keep a log of AI-assisted items; "
       "(f) comply with Egypt's Personal Data Protection Law No. 151 of 2020."),
])

S5 = ("Recommendation", [
 ("p", "Run a <b>four-week pilot</b> in one course. Generate questions with the template in <font face='Courier'>prompts/</font>, review them with the checklist, "
       "and compare preparation time and error rates against the manual process. If the results hold, extend the workflow to other courses "
       "under the data rules in Section 4. The model assists; the TA stays accountable for every question students receive."),
])

# ---------------- PDF ----------------
ss = getSampleStyleSheet()
base = ParagraphStyle("base", parent=ss["Normal"], fontName="Helvetica", fontSize=9.6, leading=12.6, spaceAfter=4)
h1 = ParagraphStyle("h1", parent=base, fontName="Helvetica-Bold", fontSize=12.5, leading=15, textColor=NAVY, spaceBefore=8, spaceAfter=4)
title = ParagraphStyle("t", parent=base, fontName="Helvetica-Bold", fontSize=19, leading=23, textColor=NAVY, spaceAfter=2)
sub = ParagraphStyle("s", parent=base, fontSize=11.5, leading=14, textColor=GREY, spaceAfter=6)
meta = ParagraphStyle("m", parent=base, fontSize=8.8, leading=11.5, textColor=GREY, spaceAfter=6)
cell = ParagraphStyle("c", parent=base, fontSize=8.6, leading=10.8, spaceAfter=0)
cellh = ParagraphStyle("ch", parent=cell, fontName="Helvetica-Bold", textColor=colors.white)

def table(rows):
    data = [[Paragraph(c, cellh if i == 0 else cell) for c in r] for i, r in enumerate(rows)]
    n = len(rows[0]); W = A4[0] - 3.6*cm
    cw = [W*0.2, W*0.38, W*0.42] if n == 3 else [W*0.26, W*0.74]
    t = Table(data, colWidths=cw, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#B8C4D3")),
        ("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, LIGHT]),
        ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),("LEFTPADDING",(0,0),(-1,-1),5)]))
    return t

def render(sec, story):
    story.append(Paragraph(sec[0], h1))
    for kind, val in sec[1]:
        if kind == "p": story.append(Paragraph(val, base))
        elif kind == "b":
            story.append(ListFlowable([ListItem(Paragraph(x, base), leftIndent=12) for x in val], bulletType="bullet", start="•", leftIndent=12, bulletFontSize=8))
        elif kind == "t": story.append(table(val)); story.append(Spacer(1, 4))

def footer(c, d):
    c.saveState(); c.setFont("Helvetica", 8); c.setFillColor(GREY)
    c.drawString(1.8*cm, 1.1*cm, "Generative AI Use-Case Brief | Page %d of 2" % d.page)
    c.restoreState()

story = [Paragraph(TITLE, title), Paragraph(SUBTITLE, sub), Paragraph(META, meta), Paragraph(INTRO, base)]
render(S1, story); render(S2, story); story.append(PageBreak())
render(S3, story); render(S4, story); render(S5, story)
SimpleDocTemplate("GenAI_UseCase_Brief.pdf", pagesize=A4, leftMargin=1.8*cm, rightMargin=1.8*cm, topMargin=1.5*cm, bottomMargin=1.7*cm,
    title=TITLE, author="Mennatallah Mohamed Salama").build(story, onFirstPage=footer, onLaterPages=footer)

# ---------------- Markdown ----------------
import re
def md(s):
    s = re.sub(r"<b>(.*?)</b>", r"**\1**", s); s = re.sub(r"<i>(.*?)</i>", r"*\1*", s)
    s = re.sub(r"<font[^>]*>(.*?)</font>", r"`\1`", s); return s.replace("<br/>", "  \n").replace("&nbsp;", " ")
out = [f"# {TITLE}", f"### {SUBTITLE}", "", md(META), "", md(INTRO), ""]
for sec in (S1, S2, S3, S4, S5):
    out += [f"## {sec[0]}", ""]
    for kind, val in sec[1]:
        if kind == "p": out += [md(val), ""]
        elif kind == "b": out += ["- " + md(x) for x in val] + [""]
        else:
            out.append("| " + " | ".join(val[0]) + " |"); out.append("|" + "---|"*len(val[0]))
            out += ["| " + " | ".join(md(c) for c in r) + " |" for r in val[1:]] + [""]
out += ["---", "*A PDF version of this brief is available in [`GenAI_UseCase_Brief.pdf`](GenAI_UseCase_Brief.pdf).*", ""]
open("README.md", "w", encoding="utf-8").write("\n".join(out))
