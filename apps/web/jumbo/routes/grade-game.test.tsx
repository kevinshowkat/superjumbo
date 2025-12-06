import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { GradeGameRoute } from "./grade-game";

describe("GradeGameRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<GradeGameRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
