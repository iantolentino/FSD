def get_document(db, user, document_id):
    row = db.execute("SELECT id, name, content FROM documents WHERE id = ? AND workspace_id = ?", (document_id, user["workspace_id"])).fetchone()
    if row is None:
        raise LookupError("Document not found")
    return row


def search(db, user, text):
    pattern = "%" + text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%"
    return db.execute(
        "SELECT id, name FROM documents WHERE workspace_id = ? AND name LIKE ? ESCAPE '\\' OR content LIKE ? ESCAPE '\\' ORDER BY id DESC LIMIT 50",
        (user["workspace_id"], pattern, pattern),
    ).fetchall()
