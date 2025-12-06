import { shallow } from "enzyme";
import React from "react";

import { GROUP } from "jumbo/testing/data";

import GroupDetails from "./group-details";

describe("GroupDetails", () => {
  let wrapper: any;
  test("matches snapshot", () => {
    wrapper = shallow(<GroupDetails group={GROUP} />);
    expect(wrapper).toMatchSnapshot();
  });
});
