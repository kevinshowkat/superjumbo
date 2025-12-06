import { shallow } from "enzyme";
import React from "react";

import LoadingIndicator from "jumbo/components/loading-indicator";

describe("LoadingIndicator", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(<LoadingIndicator />);
  });
  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
