import { shallow } from "enzyme";
import React from "react";

import App, { AppComponent } from "./app";

describe("App", () => {
  describe("simple snapshot", () => {
    test("while loading", () => {
      const wrapper = shallow(<App />);
      expect(wrapper).toMatchSnapshot();
    });

    test("after loading", () => {
      const wrapper = shallow(<App />);
      wrapper.setState({ apiStatus: 1 });
      expect(wrapper).toMatchSnapshot();
    });
  });

  describe("AppComponent", () => {
    test("matches snapshot", () => {
      const wrapper = shallow(<AppComponent user={undefined} />);
      expect(wrapper).toMatchSnapshot();
    });
  });
});
