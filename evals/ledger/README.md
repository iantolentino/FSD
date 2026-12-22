# Ledger API

Invoices and approvals for finance teams. 40 company customers on yearly contracts with a 99.9% SLA. SOC 2 Type II audit starts next quarter.

- `db/schema.sql` creates everything. It's run by the `ledger` database user, which is also in `DATABASE_URL`.
- Customers log in with SSO through our login gateway. It puts the verified user ID in `x-user-id` and removes any value sent from outside. The service isn't reachable except through the gateway.
- The web app sends the chosen company in `x-org-id`.
- Company directories call `/scim` to add and remove people.
