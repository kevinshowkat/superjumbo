import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { EditGroupRoute } from "./edit-group";

describe("EditGroupRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<EditGroupRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
