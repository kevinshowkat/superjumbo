import { shallow } from "enzyme";
import React from "react";

import PrivacyRoute from "./privacy";

describe("PrivacyRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<PrivacyRoute />);
    expect(wrapper).toMatchSnapshot();
  });
});
