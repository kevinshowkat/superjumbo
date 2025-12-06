import { shallow } from "enzyme";
import React from "react";

import InstallPrompt from "jumbo/components/install-prompt";

describe("InstallPrompt", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(<InstallPrompt />);
  });
  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
