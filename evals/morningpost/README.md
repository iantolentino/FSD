# Morning Post

News site with 400,000 readers a month and 25,000 paying subscribers. Eight developers, CI, staging, CDN, backups with restore tests, error tracking.

`web.py` is the site and `worker.py` sends the morning newsletter. The queue starts a job again if it fails or takes longer than 10 minutes. Sending to everyone takes about 25 minutes.
