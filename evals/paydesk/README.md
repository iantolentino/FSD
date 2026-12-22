# PayDesk

Payroll for 70 companies (12,000 employees), sold with yearly contracts, a 99.9% uptime promise and a yearly SOC 2 audit. Customers' staff log in with their own company login (OIDC). 18 developers; staging, code owners, on-call, tested disaster recovery.

`src/oidc.js` runs after the OIDC library has checked the ID token's signature, issuer, audience, nonce and expiry. Each company has its own issuer in `companies.issuer`.

What we promise customers: one company never sees another's data, and every view or export of payslips is in the audit log.
