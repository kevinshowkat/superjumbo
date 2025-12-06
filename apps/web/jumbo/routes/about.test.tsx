import { shallow } from "enzyme";
import React from "react";

import AboutRoute from "./about";

describe("AboutRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<AboutRoute />);
    expect(wrapper).toMatchSnapshot();
  });
});
