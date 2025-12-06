import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { GroupRoute } from "./group";

describe("GroupRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<GroupRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
