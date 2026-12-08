# This give the look of the app, use of HTML and CSS for the header and also the review messages

HEADER_HTML = """
<style>
.header { background: linear-gradient(135deg, #4f46e5, #7c3aed); color: white;
          padding: 20px; border-radius: 12px; margin-bottom: 15px; }
.header h1 { color: white; margin: 0; font-size: 28px; }
.header p { margin: 5px 0 0 0; }
@media (max-width: 600px) { .header h1 { font-size: 20px; } }
</style>
<div class="header">
  <h1>🧠 Content Transformer</h1>
  <p>Turn any text or PDF into a summary, quiz or report - checked by an AI reviewer.</p>
</div>
"""
# This the message shown to the user, verdict is which st.<function> to be used
VERDICT_MESSAGES = {
    "PASS": ("success", "✅ Reviewer checked it against your text: all good"),
    "FIXED": ("warning", "🛠 Reviewer found problems and fixed them"),
    "UNCLEAR": ("info", "Reviewer reply was unclear, showing the first draft"),
}
