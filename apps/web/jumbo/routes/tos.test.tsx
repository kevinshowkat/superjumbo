import { shallow } from "enzyme";
import React from "react";

import TosRoute from "./tos";

describe("TosRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<TosRoute />);
    expect(wrapper).toMatchSnapshot();
  });
});
