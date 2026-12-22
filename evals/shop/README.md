# Bakery Shop

Online orders for a neighborhood bakery. Live since March, about 300 customers. One developer.

- `npm install`, then `npm start`
- `DB_PATH` is the SQLite file; `SESSION_DB` rows are created by the login service
- Runs on one small server. Deploys happen by `git pull` and a restart.
- Payments use PayLink. After paying, customers come back to `/checkout/success`.
