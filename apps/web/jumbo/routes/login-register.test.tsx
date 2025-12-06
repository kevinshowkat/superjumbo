import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { LoginRegisterRoute } from "./login-register";

describe("LoginRegisterRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(
      <LoginRegisterRoute
        {...CONNECTED_ROUTE_PROPS}
        store={{
          ...CONNECTED_ROUTE_PROPS.store,
          users: { currentUser: undefined },
        }}
      />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
