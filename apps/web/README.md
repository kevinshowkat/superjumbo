# Jumbo Web

React/TypeScript client for Jumbo.

## Quickstart

```bash
cd apps/web
npm install
npm start
```

The dev server runs at `http://127.0.0.1:8080` and proxies API calls to `http://127.0.0.1:8000/api` by default.

## Configuration

Runtime values are read from `window.__JUMBO_CONFIG__` (set in `jumbo/index.html`) or build-time environment variables:

- `API_ROOT` – API base URL (defaults to `http://127.0.0.1:8000/api`).
- `STRIPE_PUBLIC_KEY` – optional Stripe publishable key.
- `VAPID_PUBLIC_KEY` – optional web push public key.

For local tweaks you can edit `jumbo/index.html` or set env vars when running `npm start` / `npm run build`.

## Testing

- Unit tests: `npm test`
- Cypress E2E: `npm run test:e2e`

## Deployment

`npm run build` builds static assets into `dist/`. A Firebase deploy script exists (`npm run deploy`) but requires your own Firebase project configuration.
