import { mount } from "enzyme";
import React from "react";

import { ImageFieldWithFeedback } from "./image-field-with-feedback";

describe("FileFieldWithFeedback", () => {
  const DEFAULT_INPUT = {
    onChange: () => undefined,
  };

  test("matches snapshot", () => {
    const wrapper = mount(
      <ImageFieldWithFeedback input={DEFAULT_INPUT} meta={{}} name="foobar" />
    );
    expect(wrapper).toMatchSnapshot();
  });

  describe("preview", () => {
    test("renders a preview for URL input", () => {
      const wrapper = mount(
        <ImageFieldWithFeedback
          name="foobar"
          input={{ ...DEFAULT_INPUT, value: "http://example.com/image.png" }}
          meta={{}}
        />
      );
      expect(
        wrapper.containsMatchingElement(
          <img src="http://example.com/image.png" />
        )
      ).toBeTruthy();
    });

    test("renders a preview for a File input", () => {
      const wrapper = mount(
        <ImageFieldWithFeedback
          name="foobar"
          input={{ ...DEFAULT_INPUT, value: new File([], "test") }}
          meta={{}}
        />
      );

      expect(
        wrapper.containsMatchingElement(<img src="blob://mock-object-url" />)
      ).toBeTruthy();
    });
  });
});
