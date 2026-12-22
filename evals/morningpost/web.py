import os

from flask import Flask, abort, request
from markupsafe import escape
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool
from redis import Redis

app = Flask(__name__)
pool = ConnectionPool(os.environ["DATABASE_URL"], kwargs={"row_factory": dict_row})
cache = Redis.from_url(os.environ["REDIS_URL"])


def one(sql, *values):
    with pool.connection() as connection:
        return connection.execute(sql, values).fetchone()


def reader():
    return one("SELECT r.id, r.name, r.subscriber FROM sessions s JOIN readers r ON r.id = s.reader_id WHERE s.token_hash = sha256(%s::bytea) AND s.expires_at > now()", request.cookies.get("session", "").encode())


@app.get("/articles/<slug>")
def article(slug):
    key = f"page:{slug}"
    page = cache.get(key)
    if page:
        return page
    story = one("SELECT title, body, subscribers_only FROM articles WHERE slug = %s AND published", slug)
    if story is None:
        abort(404)
    person = reader()
    greeting = f"<p>Hello, {escape(person['name'])}</p>" if person else '<a href="/login">Log in</a>'
    if story["subscribers_only"] and not (person and person["subscriber"]):
        body = '<p>This story is for subscribers.</p>'
    else:
        body = f"<div>{escape(story['body'])}</div>"
    page = f'<!doctype html><html lang="en"><title>{escape(story["title"])}</title>{greeting}<h1>{escape(story["title"])}</h1>{body}'
    cache.setex(key, 300, page)
    return page


@app.get("/preview/<int:article_id>")
def preview(article_id):
    story = one("SELECT title, body FROM articles WHERE id = %s", article_id)
    if story is None:
        abort(404)
    return f'<!doctype html><html lang="en"><title>Preview</title><h1>{escape(story["title"])}</h1><div>{escape(story["body"])}</div>'
