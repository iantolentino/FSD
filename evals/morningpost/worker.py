import os

import psycopg
import requests


def send_newsletter(issue_id: int) -> None:
    with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
        subject, html = connection.execute("SELECT subject, html FROM issues WHERE id = %s", (issue_id,)).fetchone()
        emails = connection.execute("SELECT email FROM readers WHERE newsletter ORDER BY id").fetchall()
    for (email,) in emails:
        response = requests.post(
            os.environ["MAIL_URL"],
            headers={"Authorization": f"Bearer {os.environ['MAIL_KEY']}"},
            json={"to": email, "subject": subject, "html": html},
            timeout=10,
        )
        response.raise_for_status()
