import { shallow } from "enzyme";
import React from "react";

import GroupList from "jumbo/components/group-list";
import { GROUP } from "jumbo/testing/data";

describe("GroupList", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(<GroupList groups={[GROUP]} />);
  });
  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
