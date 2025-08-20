import re
from .models import EmailTask

EMAIL_RE = re.compile(r"[\w\.-]+@[\w\.-]+\.[A-Za-z]{2,}" )

def _extract_emails(text: str):
    return list(dict.fromkeys(EMAIL_RE.findall(text)))  # dedupe preserve order

def parse_email_task(command: str) -> EmailTask:
    text = command.strip()

    # Extract explicit Subject/Body chunks if present
    subj = None
    body = None

    subj_match = re.search(r"(?i)\bsubject\s*:\s*(.+?)(?:\s+body\s*:|$)", text)
    if subj_match:
        subj = subj_match.group(1).strip()

    body_match = re.search(r"(?i)\bbody\s*:\s*(.+)$", text, re.DOTALL)
    if body_match:
        body = body_match.group(1).strip().strip("'\"")

    # Fallback: look for quoted text as body
    if not body:
        quote = re.search(r"'([^']+)'|\"([^\"]+)\"", text)
        if quote:
            body = next(g for g in quote.groups() if g)  # first non-None

    # Recipients
    emails = _extract_emails(text)

    # Subject heuristic if still missing
    if not subj:
        # Try to craft from common phrasing
        m = re.search(r"(?i)about\s+([^\.;!\n]+)", text)
        if m:
            subj = m.group(1).strip().capitalize()
        elif body:
            subj = (body.splitlines()[0][:60] + ("…" if len(body.splitlines()[0])>60 else ""))
        else:
            subj = "Automated message"

    # Body heuristic if missing
    if not body:
        body = f"Hello,\n\n{su
bj}.\n\nBest regards."

    task = EmailTask(
        action="send_email",
        to=emails or [],
        subject=subj,
        body=body
    )
    return task
