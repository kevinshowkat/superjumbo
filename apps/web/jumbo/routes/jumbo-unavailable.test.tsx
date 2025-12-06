import { shallow } from "enzyme";
import React from "react";

import JumboUnavailableRoute from "./jumbo-unavailable";

describe("JumboUnavailableRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<JumboUnavailableRoute />);
    expect(wrapper).toMatchSnapshot();
  });
});
