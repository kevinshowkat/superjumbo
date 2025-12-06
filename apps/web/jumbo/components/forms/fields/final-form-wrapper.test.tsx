import { mount } from "enzyme";
import React from "react";
import { Form } from "react-final-form";

import FinalFormWrapper, {
  FinalFormProps,
  SharedProps,
} from "./final-form-wrapper";

const SimpleField: React.FC<FinalFormProps & SharedProps> = () => {
  return null;
};

describe("FinalFormWrapper", () => {
  test("generates the correct component and matches snapshot", () => {
    const WrappedField = FinalFormWrapper(SimpleField);
    // Inject into a form since Fields can't exist outside of a form.
    const wrapper = mount(
      <Form
        onSubmit={() => undefined}
        render={() => {
          return <WrappedField name="foobar" />;
        }}
      />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
