# Content Transformer - GenAI Platform for Automated Content Transformation
CDS208 - Emerging Tools and Applications - Final Project

A Streamlit app that turns pasted text or a PDF into a **Summary, Quiz or Report**.
It uses 2 AI steps: **Generate** a draft, then **Review** it against the original text and fix anything made up.
Every run is saved to `log.csv` and shown in a Power BI dashboard.

## Group members
| Name | Student ID | Role | Folder |
|---|---|---|---|
| | | Member 1 - Team lead, main app, PDF reading | `member1_app/` |
| | | Member 2 - Prompts and AI agent | `member2_agent/` |
| | | Member 3 - Design (HTML, CSS, JavaScript) | `member3_design/` |
| | | Member 4 - Log, Power BI, testing | `member4_data/` |

## Project structure
```
member1_app/       app.py (web app), pdf_utils.py (read PDF, clean text)
member2_agent/     agent.py (AI call + Generate -> Review), prompts.py (prompt text)
member3_design/    styles.py (HTML/CSS for the app), landing_page.html (HTML + CSS + JavaScript)
member4_data/      logger.py (saves log.csv), test_project.py (tests)
requirements.txt
```

## How to run
1. Install Python, then in the project folder:
   ```
   pip install -r requirements.txt
   ```
2. Get a free API key: https://aistudio.google.com -> "Get API key".
3. Create a file called `.env` in the project folder and write:
   ```
   GEMINI_API_KEY=your_key_here
   ```
   (Never upload `.env` to GitHub - it is already in `.gitignore`.)
4. Start the app:
   ```
   streamlit run member1_app/app.py
   ```
5. Run the tests:
   ```
   python -m pytest member4_data
   ```

If you get a "model not found" error, add `GEMINI_MODEL=<current model name>` to `.env`.

## How it works
1. The user pastes text or uploads a PDF, and picks Summary / Quiz / Report.
2. The text is cleaned and cut to 12,000 characters (`pdf_utils.py`).
3. **Step 1 - Generate:** the AI writes a draft using a prompt (`prompts.py`, `agent.py`).
4. **Step 2 - Review:** a second AI call checks the draft against the source and fixes unsupported statements.
5. The result is shown with a PASS / FIXED message, and can be downloaded.
6. The run is saved to `log.csv` (`logger.py`), which Power BI reads.

## Course topics used
| Topic | Where |
|---|---|
| HTML, CSS, JavaScript | `styles.py`, `landing_page.html` |
| Responsive design | CSS media queries in both files |
| Prompt engineering | `prompts.py` |
| Agentic AI / automation | `agent.py` (Generate -> Review) |
| Python + Streamlit | `app.py` |
| Power BI | dashboard built from `log.csv` |
| Git and GitHub | branches and pull requests |

## Git rules
- Don't push straight to `main`. Make your own branch: `git checkout -b member2/agent`
- Commit often with clear messages: `git commit -m "Improve quiz prompt"`
- Push and open a Pull Request; a teammate checks it, then merge.

## Why it is different from a normal chatbot
- A review step checks the answer against your text before you see it
- Quizzes include evidence copied from your text
- Every run is logged and shown in a dashboard

## Limits
The reviewer is also an AI, so it can still miss errors. Long text is cut to 12,000 characters. Scanned PDFs (images) don't work.
