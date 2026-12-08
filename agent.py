# agent.py - calls the AI and runs the 2 steps: Generate -> Review (Member 2)

import os
import time

import requests
from dotenv import load_dotenv

try:
    from prompts import LEVEL_GUIDE, PROMPTS, REVIEW_PROMPT              # flat layout (GitHub repo)
except ImportError:
    from member2_agent.prompts import LEVEL_GUIDE, PROMPTS, REVIEW_PROMPT  # folder layout

load_dotenv()  # reads GEMINI_API_KEY from the .env file in the project root

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def ask_ai(prompt, retries=1):
    """Send one prompt to the Gemini API and return the text answer.
    If the call fails (busy server, network), wait 2 seconds and try again."""
    for attempt in range(retries + 1):
        try:
            return _call_gemini(prompt)
        except Exception:
            if attempt == retries:
                raise
            time.sleep(2)


def _call_gemini(prompt):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise Exception("No GEMINI_API_KEY found. Add it to your .env file.")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    response = requests.post(
        url,
        headers={"x-goog-api-key": key},
        json={"contents": [{"parts": [{"text": prompt}]}]},
        timeout=60,
    )
    if response.status_code != 200:
        raise Exception(f"AI error {response.status_code}: {response.text[:200]}")
    parts = response.json()["candidates"][0]["content"]["parts"]
    return "".join(p.get("text", "") for p in parts).strip()


def parse_review(reply, draft):
    """Read the reviewer's reply. Returns (verdict, notes, final_text)."""
    upper = reply.upper()
    verdict = "UNCLEAR"          # reviewer did not follow the format -> keep the draft
    final = draft
    if "VERDICT: FIXED" in upper:
        verdict = "FIXED"
        if "FINAL:" in reply:
            final = reply.split("FINAL:", 1)[1].strip() or draft
    elif "VERDICT: PASS" in upper:
        verdict = "PASS"

    notes = ""
    if "NOTES:" in reply:
        notes = reply.split("NOTES:", 1)[1].split("FINAL:")[0].strip()
    return verdict, notes, final


def run_agent(text, kind, level):
    """Step 1: generate a draft.  Step 2: review it against the source text."""
    level_text = LEVEL_GUIDE.get(level, level)
    draft = ask_ai(PROMPTS[kind].format(level=level_text, text=text))
    reply = ask_ai(REVIEW_PROMPT.format(text=text, draft=draft))
    verdict, notes, final = parse_review(reply, draft)
    return {"draft": draft, "final": final, "verdict": verdict, "notes": notes}
