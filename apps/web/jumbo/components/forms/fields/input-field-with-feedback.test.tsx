import { mount } from "enzyme";
import React from "react";

import { InputFieldWithFeedback } from "./input-field-with-feedback";

describe("InputFieldWithFeedback", () => {
  test("matches snapshot", () => {
    const wrapper = mount(
      <InputFieldWithFeedback name="foo" input={{}} meta={{}} />
    );
    expect(wrapper).toMatchSnapshot();
  });

  test("can render password", () => {
    const wrapper = mount(
      <InputFieldWithFeedback
        name="password"
        type="password"
        input={{}}
        meta={{}}
      />
    );
    expect(
      wrapper.containsMatchingElement(<input type="password"></input>)
    ).toBeTruthy();
  });
});
