import { shallow } from "enzyme";
import React from "react";

import HowToPlayModal from "jumbo/components/how-to-play-modal";

describe("HowToPlayModal", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(<HowToPlayModal />);
  });
  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
