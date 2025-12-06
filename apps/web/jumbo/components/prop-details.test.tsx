import { shallow } from "enzyme";
import React from "react";

import PropDetails from "jumbo/components/prop-details";
import { PROP } from "jumbo/testing/data";

describe("PropDetails", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(<PropDetails prop={PROP} />);
  });
  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
