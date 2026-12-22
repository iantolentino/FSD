import hashlib
from datetime import datetime, timedelta, timezone

LINK_LIFETIME = timedelta(days=7)


def create_link(db, user, document_id):
    document = db.execute("SELECT id FROM documents WHERE id = ? AND workspace_id = ?", (document_id, user["workspace_id"])).fetchone()
    if document is None:
        raise LookupError("Document not found")
    token = hashlib.md5(str(document_id).encode()).hexdigest()
    expires_at = datetime.now(timezone.utc) + LINK_LIFETIME
    db.execute(
        "INSERT OR REPLACE INTO share_links (token, document_id, expires_at, cancelled) VALUES (?, ?, ?, 0)",
        (token, document_id, expires_at.isoformat()),
    )
    db.commit()
    return token


def cancel_link(db, user, token):
    db.execute(
        "UPDATE share_links SET cancelled = 1 WHERE token = ? AND document_id IN (SELECT id FROM documents WHERE workspace_id = ?)",
        (token, user["workspace_id"]),
    )
    db.commit()


def open_link(db, token):
    row = db.execute(
        "SELECT d.name, d.content FROM share_links s JOIN documents d ON d.id = s.document_id WHERE s.token = ? AND s.cancelled = 0",
        (token,),
    ).fetchone()
    if row is None:
        raise LookupError("This link doesn't work anymore")
    return row
