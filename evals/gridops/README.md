# GridOps

Lets 15 power companies watch and switch their substation breakers remotely. Contracts include a 99.95% uptime promise, yearly penetration tests and ISO 27001. 25 engineers, change approvals, staging with simulated breakers, on-call day and night.

Roles: `viewer` can only watch, `operator` can switch breakers. Company systems connect with an API key.

Recovery: the database is restored into a test environment every week by `scripts/restore-test.sh`, which reports to #ops.
