import { shallow } from "enzyme";
import React from "react";

import Alert from "jumbo/components/alert";

describe("Alert", () => {
  let wrapper: any;
  describe("without an alert key", () => {
    test("shows by default", () => {
      wrapper = shallow(<Alert />);
      expect(wrapper.get(0)).not.toBeNull();
    });

    test("should close", () => {
      wrapper = shallow(<Alert dismissible />);
      wrapper.prop("onClose")();
      expect(wrapper.get(0)).toBeNull();
    });
  });

  describe("with an alert key", () => {
    afterEach(() => {
      localStorage.clear();
    });

    test("does not show if the alert key is true", () => {
      localStorage.setItem("alert-foobar", "true");
      wrapper = shallow(<Alert dismissible alertKey="foobar" />);
      expect(wrapper.get(0)).toBeNull();
    });

    test("stores the flag in localstorage", () => {
      wrapper = shallow(<Alert dismissible alertKey="foobar" />);
      wrapper.prop("onClose")();
      expect(localStorage.getItem("alert-foobar")).toEqual("true");
    });
  });
});
