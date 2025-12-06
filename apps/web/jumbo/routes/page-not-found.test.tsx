import { shallow } from "enzyme";
import React from "react";

import { PageNotFoundRoute } from "./page-not-found";

describe("PageNotFoundRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<PageNotFoundRoute />);
    expect(wrapper).toMatchSnapshot();
  });
});
