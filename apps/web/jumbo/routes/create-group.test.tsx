import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { CreateGroupRoute } from "./create-group";

describe("CreateGroupRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<CreateGroupRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
