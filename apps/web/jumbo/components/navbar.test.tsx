import { shallow } from "enzyme";
import React from "react";

import Navbar from "jumbo/components/navbar";
import { USER } from "jumbo/testing/data";

describe("Navbar", () => {
  let wrapper: any;
  test("matches snapshot while logged out", () => {
    wrapper = shallow(<Navbar />);
    expect(wrapper).toMatchSnapshot();
  });

  test("matches snapshot while logged in", () => {
    wrapper = shallow(<Navbar user={USER} />);
    expect(wrapper).toMatchSnapshot();
  });

  test("hides for logged out users on specific paths", () => {
    wrapper = shallow(<Navbar location={{ pathname: "/game/1/play" }} />);
    expect(wrapper.isEmptyRender()).toBeTruthy();
  });
});
