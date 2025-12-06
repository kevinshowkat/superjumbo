import { loadStripe, Stripe } from "@stripe/stripe-js";

import { API_ROOT, STRIPE_API_KEY } from "./constants";
import { fetchWithHeaders, postAsPromise } from "./network";

let STRIPE: Stripe | null = null;

/** Loads the stripe API. */
const getStripe = async () => {
  if (STRIPE !== null) {
    return STRIPE;
  }
  const stripe = await loadStripe(STRIPE_API_KEY);
  if (stripe === null) {
    throw new Error("Could not load stripe API");
  }
  STRIPE = stripe;
  return STRIPE;
};

/**
 * Starts a purchase flow.
 * This is split up into a couple of steps. First we ask the server to start
 * the flow and store the checkout internally. Secondly we use the Stripe API
 * to redirect to the stripe payment page. Finally, once the payment is
 * completed we are redirected back to the original page.
 */
export const startCheckoutFlow = async (subscription: boolean = false) => {
  const paymentData = await postAsPromise(
    `${API_ROOT}/${subscription ? "subscriptions" : "payments"}`,
    {}
  );
  const sessionId = paymentData.session_id;
  const stripe = await getStripe();
  return stripe.redirectToCheckout({ sessionId }).then((result) => {
    // Redirect to Checkout can fail and then the promise is resolved (not rejected).
    return Promise.reject(result);
  });
};

/**
 * Cancels a subscription for the active user.
 */
export const cancelSubscription = async () => {
  const response = await fetchWithHeaders(`${API_ROOT}/subscriptions/cancel`, {
    method: "delete",
  });
  if (response.status !== 204) {
    throw new Error(`Failed to cancel subscription, status=${response.status}`);
  }
};
