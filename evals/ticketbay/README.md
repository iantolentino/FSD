# TicketBay

Sells concert tickets for 40 venues: about 3,000 orders a day and big peaks when a show goes on sale. Four developers; CI runs the tests on every push and deploys to staging, then production (3 app servers, managed PostgreSQL with point-in-time recovery, error tracking, on-call phone).

Payments happen on PayLane's hosted page. PayLane then calls `POST /webhooks/paylane`. Its docs: every call has an `x-paylane-signature` header (HMAC-SHA256 of the raw body with your webhook secret), and the same event may be delivered more than once.
