import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { CreatePropRoute } from "./create-prop";

describe("CreatePropRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<CreatePropRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
