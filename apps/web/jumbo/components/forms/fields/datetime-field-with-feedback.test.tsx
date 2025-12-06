import { mount } from "enzyme";
import React from "react";

import { DatetimeFieldWithFeedback } from "./datetime-field-with-feedback";

describe("DatetimeFieldWithFeedback", () => {
  test("matches snapshot", () => {
    const wrapper = mount(
      <DatetimeFieldWithFeedback input={{}} meta={{}} name="foobar" />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
