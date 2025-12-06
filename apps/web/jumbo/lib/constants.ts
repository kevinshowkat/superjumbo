const runtimeConfig =
  (typeof window !== "undefined" && (window as any).__JUMBO_CONFIG__) || null;

const apiRootFromWindow =
  runtimeConfig && runtimeConfig.API_ROOT
    ? runtimeConfig.API_ROOT
    : typeof window !== "undefined" && (window as any).API_URL;
const apiRootFromEnv =
  process.env.API_ROOT ||
  process.env.REACT_APP_API_ROOT ||
  (process.env.NODE_ENV !== "production"
    ? "http://127.0.0.1:8000/api"
    : undefined);

export const API_ROOT = apiRootFromWindow || apiRootFromEnv || "/api";

const vapidFromWindow =
  runtimeConfig && runtimeConfig.VAPID_PUBLIC_KEY
    ? runtimeConfig.VAPID_PUBLIC_KEY
    : null;
export const VAPID_SERVER_PUBLIC_KEY =
  vapidFromWindow ||
  process.env.VAPID_PUBLIC_KEY ||
  process.env.REACT_APP_VAPID_PUBLIC_KEY ||
  "";

const stripeFromWindow =
  runtimeConfig && runtimeConfig.STRIPE_PUBLIC_KEY
    ? runtimeConfig.STRIPE_PUBLIC_KEY
    : null;
export const STRIPE_API_KEY =
  stripeFromWindow ||
  process.env.STRIPE_PUBLIC_KEY ||
  process.env.REACT_APP_STRIPE_PUBLIC_KEY ||
  "";
