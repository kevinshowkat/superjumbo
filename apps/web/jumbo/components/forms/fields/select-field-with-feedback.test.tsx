import { mount } from "enzyme";
import React from "react";

import { SelectFieldWithFeedback } from "./select-field-with-feedback";

describe("SelectFieldWithFeedback", () => {
  test("matches snapshot", () => {
    const wrapper = mount(
      <SelectFieldWithFeedback
        options={[
          { value: "foo", display: "Foo" },
          { value: "bar", display: "Bar" },
        ]}
        input={{}}
        meta={{}}
        name="foobar"
      />
    );
    expect(wrapper).toMatchSnapshot();
  });

  test("with an extra blank", () => {
    const wrapper = mount(
      <SelectFieldWithFeedback
        options={[
          { value: "foo", display: "Foo" },
          { value: "bar", display: "Bar" },
        ]}
        input={{}}
        meta={{}}
        name="foobar"
        includeBlank
      />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
