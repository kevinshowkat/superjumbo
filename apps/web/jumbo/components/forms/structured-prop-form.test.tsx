import { mount } from "enzyme";
import React from "react";
import { Form } from "react-final-form";

import StructuredPropForm, {
  convertFormDataToConfig,
  InputField,
} from "./structured-prop-form";

const TESTING_OPTIONS = {
  expressions: {
    simple_expression: {
      display: "Simple Expression",
      id: "simple_expression",
      input: ["simple_type"],
      output: "float",
    },
  },
  types: {
    simple_type: {
      display: "A simple type",
      options: [{ id: "foo", display: "Foo" }],
    },
  },
};

describe("StructuredPropForm", () => {
  describe("full rendering", () => {
    test("matches snapshot", () => {
      const wrapper = mount(
        <StructuredPropForm
          onSubmit={() => undefined}
          options={TESTING_OPTIONS}
        />
      );
      expect(wrapper).toMatchSnapshot();
    });
  });

  describe("processing form data", () => {
    let formData: any;

    beforeEach(() => {
      formData = {
        "expression-1": "nfl_team",
        "expression-2": "nfl_player",
        "values-1-0": "foobar",
        "values-1-1": "foobaz",
        "values-2-0": "bar",
      };
    });

    test("properly parses expressions", () => {
      const result = convertFormDataToConfig(formData);
      expect(result.values[0].id).toEqual("nfl_team");
    });

    test("properly parses expression values", () => {
      const result = convertFormDataToConfig(formData);
      expect(result.values[0].values.length).toEqual(2);
      expect(result.values[0].values[0]).toEqual("foobar");
      expect(result.values[1].values.length).toEqual(1);
      expect(result.values[1].values[0]).toEqual("bar");
    });

    test("handles any order", () => {
      formData = {
        "expression-1": "nfl_team",
        "expression-2": "nfl_player",
        "values-2-0": "bar",
        // tslint:disable-next-line: object-literal-sort-keys
        "values-1-1": "foobaz",
        "values-1-0": "foobar",
      };
      const result = convertFormDataToConfig(formData);
      expect(result.values[0].values.length).toEqual(2);
      expect(result.values[0].values[0]).toEqual("foobar");
      expect(result.values[1].values.length).toEqual(1);
      expect(result.values[1].values[0]).toEqual("bar");
    });
  });

  describe("InputField", () => {
    const POSSIBLE_TYPES = {
      foobar: {
        display: "Foobar",
        options: [
          { id: "foo", display: "foo" },
          { id: "bar", display: "Bar" },
        ],
      },
    };
    test("renders a select for options", () => {
      const wrapper = mount(
        <Form
          onSubmit={() => undefined}
          render={() => {
            return (
              <InputField
                inputType="foobar"
                suffix=""
                possibleTypes={POSSIBLE_TYPES}
              />
            );
          }}
        ></Form>
      );
      expect(wrapper.find("option")).toHaveLength(3);
    });

    test("renders a simple input for floats", () => {
      const wrapper = mount(
        <Form
          onSubmit={() => undefined}
          render={() => {
            return (
              <InputField
                inputType="float"
                suffix=""
                possibleTypes={POSSIBLE_TYPES}
              />
            );
          }}
        ></Form>
      );
      expect(wrapper.find("input")).toHaveLength(1);
    });
  });
});
