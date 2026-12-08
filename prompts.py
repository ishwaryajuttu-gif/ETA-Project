# prompts.py - all the prompt text (Member 2: improve these!)

PROMPTS = {
    "Summary": """Summarise the text below for a {level} reader.
Use 6 to 8 bullet points, most important first. Use ONLY the text, do not add facts.

TEXT:
{text}""",

    "Quiz": """Make a quiz of 6 questions from the text below for a {level} learner.
Mix multiple choice (A-D) and true/false. For each question write:
Q: the question
Answer: the correct answer
Evidence: a short phrase copied from the text that proves the answer
Use ONLY the text.

TEXT:
{text}""",

    "Report": """Write a short report (about 400 words) from the text below for a {level} reader.
Use headings: Overview, Key Points, Details, Conclusion. Use ONLY the text.

TEXT:
{text}""",
}

REVIEW_PROMPT = """You are a strict reviewer. Compare the DRAFT with the SOURCE.
Check that every statement in the draft is supported by the source and nothing is made up.

Reply in exactly this format:
VERDICT: PASS   (draft is fine)   or   VERDICT: FIXED   (you corrected it)
NOTES: one or two sentences
FINAL:
the final text (the draft if PASS, the corrected version if FIXED)

SOURCE:
{text}

DRAFT:
{draft}"""
