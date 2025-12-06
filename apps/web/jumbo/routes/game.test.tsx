import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { GameRoute } from "./game";

describe("GameRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<GameRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
