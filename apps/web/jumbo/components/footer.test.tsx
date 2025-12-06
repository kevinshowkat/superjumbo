import { shallow } from "enzyme";
import React from "react";

import Footer from "jumbo/components/footer";

describe("Footer", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(<Footer />);
  });
  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
