import { mount } from "enzyme";
import React from "react";

import GenericFieldWithFeedback from "./generic-field-with-feedback";

describe("GenericFieldWithFeedback", () => {
  describe("rendering a simple field", () => {
    test("matches snapshot", () => {
      const wrapper = mount(
        <GenericFieldWithFeedback
          name="foobar"
          input={{}}
          meta={{}}
          renderInput={() => null}
        />
      );
      expect(wrapper).toMatchSnapshot();
    });

    test("infers the label from the name", () => {
      const wrapper = mount(
        <GenericFieldWithFeedback
          name="foobar"
          input={{}}
          meta={{}}
          renderInput={() => null}
        />
      );
      expect(
        wrapper.containsMatchingElement(<label>Foobar</label>)
      ).toBeTruthy();
    });

    test("accepts a label", () => {
      const wrapper = mount(
        <GenericFieldWithFeedback
          name="foobar"
          label="Baz"
          input={{}}
          meta={{}}
          renderInput={() => null}
        />
      );
      expect(wrapper.containsMatchingElement(<label>Baz</label>)).toBeTruthy();
    });

    test("can hide label", () => {
      const wrapper = mount(
        <GenericFieldWithFeedback
          name="foobar"
          label="Baz"
          hideLabel={true}
          input={{}}
          meta={{}}
          renderInput={() => null}
        />
      );
      expect(wrapper.containsMatchingElement(<label>Baz</label>)).toBeFalsy();
    });
  });

  test("renders any feedback", () => {
    const wrapper = mount(
      <GenericFieldWithFeedback
        name="foobar"
        label="Baz"
        input={{}}
        meta={{ error: "Error!" }}
        renderInput={() => null}
      />
    );
    expect(wrapper.containsMatchingElement(<small>Error!</small>)).toBeTruthy();
  });
});
