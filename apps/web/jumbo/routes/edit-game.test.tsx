import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { EditGameRoute } from "./edit-game";

describe("EditGameRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<EditGameRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
