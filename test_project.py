# test_project.py - simple tests (Member 4)
# Run from the project root with:   python -m pytest member4_data

from member1_app.pdf_utils import MAX_CHARS, clean_text
from member2_agent.agent import parse_review
from member4_data.logger import get_stats, load_log, save_log


def test_clean_text_removes_extra_spaces():
    text, was_cut = clean_text("hello    world\n\n\nbye")
    assert text == "hello world bye"
    assert was_cut is False


def test_clean_text_cuts_long_text():
    text, was_cut = clean_text("a " * 20000)
    assert len(text) == MAX_CHARS
    assert was_cut is True


def test_review_pass_keeps_draft():
    verdict, notes, final = parse_review("VERDICT: PASS\nNOTES: all good\nFINAL:\nignored", "DRAFT")
    assert verdict == "PASS"
    assert final == "DRAFT"
    assert notes == "all good"


def test_review_fixed_uses_new_text():
    verdict, notes, final = parse_review("VERDICT: FIXED\nNOTES: removed a claim\nFINAL:\nNew text", "DRAFT")
    assert verdict == "FIXED"
    assert final == "New text"


def test_review_unclear_keeps_draft():
    verdict, notes, final = parse_review("looks fine to me", "DRAFT")
    assert verdict == "UNCLEAR"
    assert final == "DRAFT"


def test_log_saves_and_stats(tmp_path):
    file = str(tmp_path / "log.csv")
    save_log("Summary", "Beginner", 1000, 300, "PASS", 2.0, True, file=file)
    save_log("Quiz", "Beginner", 1000, 300, "FIXED", 4.0, True, file=file)
    log = load_log(file)
    assert len(log) == 2
    stats = get_stats(log)
    assert stats["runs"] == 2
    assert stats["avg_seconds"] == 3.0
    assert stats["pass_rate"] == 50
