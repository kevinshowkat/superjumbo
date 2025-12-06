import { shallow } from "enzyme";
import React from "react";

import HardcodedPropForm from "./hardcoded-prop-form";

describe("HardcodedPropForm", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<HardcodedPropForm onSubmit={() => undefined} />);
    expect(wrapper).toMatchSnapshot();
  });
});
