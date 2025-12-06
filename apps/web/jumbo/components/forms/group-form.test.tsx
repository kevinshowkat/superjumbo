import { shallow } from "enzyme";
import React from "react";

import GroupForm from "./group-form";

describe("GroupForm", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<GroupForm onSubmit={() => undefined} />);
    expect(wrapper).toMatchSnapshot();
  });
});
