import { mount } from "enzyme";
import React from "react";

import { CheckFieldWithFeedback } from "./check-field-with-feedback";

describe("CheckFieldWithFeedback", () => {
  test("matches snapshot", () => {
    const wrapper = mount(
      <CheckFieldWithFeedback input={{}} meta={{}} name="foobar" />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
