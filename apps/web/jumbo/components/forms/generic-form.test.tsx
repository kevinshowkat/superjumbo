import { mount, shallow } from "enzyme";
import React from "react";

import GenericForm, { preprocessData } from "./generic-form";

const onSubmit = () => undefined;

describe("GenericForm", () => {
  test("renders with a single field", () => {
    const wrapper = mount(
      <GenericForm fields={[{ name: "foobar" }]} onSubmit={onSubmit} />
    );
    expect(wrapper).toMatchSnapshot();
  });

  test("renders with multiple fields", () => {
    const wrapper = mount(
      <GenericForm
        fields={[{ name: "foobar" }, { name: "foobaz" }]}
        onSubmit={onSubmit}
      />
    );
    expect(wrapper).toMatchSnapshot();
  });

  test("renders with a custom submit button", () => {
    const wrapper = mount(
      <GenericForm
        fields={[{ name: "foobar" }]}
        onSubmit={onSubmit}
        submitLabel="Do the thing!"
      />
    );
    expect(wrapper).toMatchSnapshot();
  });

  test("handles different input types", () => {
    const wrapper = mount(
      <GenericForm
        fields={[
          { name: "simple-input" },
          { name: "datetime", type: "datetime" },
          { name: "image", type: "image" },
          { name: "check", type: "check" },
          {
            name: "select",
            options: [{ value: "foo", display: "Foo" }],
            type: "select",
          },
        ]}
        onSubmit={onSubmit}
      />
    );

    expect(wrapper).toMatchSnapshot();
  });

  describe("preprocess on submit", () => {
    test("processes image field", async () => {
      const dataUrl = "http://example.com/image.png";
      fetchMock.mockResponseOnce(JSON.stringify({ data: dataUrl }));
      const processedData = await preprocessData(
        { image: new File([], "test.txt") },
        [{ name: "image", type: "image" }]
      );
      expect(processedData.image).toEqual(dataUrl);
    });

    test("processes location field", async () => {
      const processedData = await preprocessData(
        { location: { lat: 1, lng: -1 } },
        [{ name: "location", type: "location" }]
      );
      expect(processedData.latitude).toEqual(1);
      expect(processedData.longitude).toEqual(-1);
    });
  });

  describe("with initial values", () => {
    test("handles location initial values", () => {
      const wrapper = shallow(
        <GenericForm
          fields={[{ name: "location", type: "location" }]}
          onSubmit={onSubmit}
          initialValues={{ latitude: 1.0, longitude: 1.0 }}
        />
      );
      expect(wrapper).toMatchSnapshot();
    });
  });
});
