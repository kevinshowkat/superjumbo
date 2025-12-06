import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { CreateGameRoute } from "./create-game";

describe("CreateGameRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<CreateGameRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
