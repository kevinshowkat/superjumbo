import { mount } from "enzyme";
import React from "react";
import Helmet from "react-helmet";
import { Provider } from "react-redux";
import configureStore, { MockStoreEnhanced } from "redux-mock-store";

import LoadingIndicator from "jumbo/components/loading-indicator";

import connectRoute, { ConnectedRouteProps } from "./connect-route";

const mockStore = configureStore([]);

const SimpleRoute: React.FC<ConnectedRouteProps> = () => {
  return null;
};

const mountInProvider = (Route: any, store: MockStoreEnhanced<any, any>) => {
  return mount(
    <Provider store={store}>
      <Route match={{ params: {} }} />
    </Provider>
  );
};

describe("connectRoute", () => {
  let store: MockStoreEnhanced<any, any>;
  beforeEach(() => {
    store = mockStore({
      foo: 1,
    });
  });

  describe("title", () => {
    test("includes the title", () => {
      const ConnectedRoute = connectRoute(SimpleRoute, "My Title");
      mountInProvider(ConnectedRoute, store);
      const helmet = Helmet.peek();
      expect(helmet.title).toEqual("Wager Town | My Title");
    });

    test("includes a default title", () => {
      const ConnectedRoute = connectRoute(SimpleRoute);
      mountInProvider(ConnectedRoute, store);
      const helmet = Helmet.peek();
      expect(helmet.title).toEqual("Wager Town | Bet on your way.");
    });

    test("support prop based titles", () => {
      const ConnectedRoute = connectRoute(
        SimpleRoute,
        (props) => `Game ${props.store.foo}`
      );
      mountInProvider(ConnectedRoute, store);
      const helmet = Helmet.peek();
      expect(helmet.title).toEqual("Wager Town | Game 1");
    });
  });

  describe("loading resources", () => {
    test("shows the loading indicator until resources are loaded", async () => {
      let resourceLoaded: any;
      const resourceLoadedPromise = new Promise(
        (resolve) => (resourceLoaded = resolve)
      );
      const WaitingRoute = connectRoute(SimpleRoute, "Title", [
        () => resourceLoadedPromise,
      ]);

      const wrapper = mountInProvider(WaitingRoute, store);
      // Make sure we show the loading indicator
      expect(
        wrapper.containsMatchingElement(<LoadingIndicator />)
      ).toBeTruthy();
      // Finish loading the resource.
      resourceLoaded();
      // Give the promises time to resolve before checking if we loaded.
      await new Promise((resolve) => setTimeout(resolve, 0));
      wrapper.update();
      expect(wrapper.containsMatchingElement(<LoadingIndicator />)).toBeFalsy();
    });
  });
});
