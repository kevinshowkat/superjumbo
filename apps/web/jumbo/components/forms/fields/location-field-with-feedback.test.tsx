import { shallow } from "enzyme";
import React from "react";

import { LocationFieldWithFeedback } from "./location-field-with-feedback";

describe("LocationFieldWithFeedback", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(
      <LocationFieldWithFeedback name="location" input={{}} meta={{}} />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
