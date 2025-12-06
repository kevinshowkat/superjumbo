import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { LogoutRoute } from "./logout";

describe("LogoutRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<LogoutRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
