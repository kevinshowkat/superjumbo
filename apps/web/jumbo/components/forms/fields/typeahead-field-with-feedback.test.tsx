import { shallow } from "enzyme";
import React from "react";

import { TypeaheadFieldWithFeedback } from "./typeahead-field-with-feedback";

describe("TypeaheadFieldWithFeedback", () => {
  test("matches snapshot", () => {
    // For some reason mount causes an OOM from Jest, so just use shallow here.
    const wrapper = shallow(
      <TypeaheadFieldWithFeedback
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
});
