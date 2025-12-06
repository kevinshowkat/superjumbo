import React from "react";
import Button from "react-bootstrap/Button";
import BootstrapForm from "react-bootstrap/Form";
import { Field, Form } from "react-final-form";

import InputFieldWithFeedback from "./fields/input-field-with-feedback";
import SelectFieldWithFeedback from "./fields/select-field-with-feedback";
import TypeaheadFieldWithFeedback from "./fields/typeahead-field-with-feedback";

interface Expression {
  id: string;
  display: string;
  input: string[];
  output: string;
}
interface ExpressionType {
  display: string;
  options: Array<{ id: string; display: string }>;
}

interface StructuredPropOptions {
  expressions: { [index: string]: Expression };
  types: { [index: string]: ExpressionType };
}

interface StructuredExpressionProps {
  suffix: string;
  // Possible expressions is a list for ease of iteration
  possibleExpressions: Expression[];
  // Possible types is an object for ease of indexing.
  possibleTypes: { [index: string]: ExpressionType };
  currentExpression?: Expression;
}

export const InputField: React.FC<{
  inputType: string;
  possibleTypes: { [index: string]: ExpressionType };
  suffix: string;
}> = ({ inputType, possibleTypes, suffix }) => {
  const name = `values-${suffix}`;
  const label = possibleTypes[inputType]
    ? possibleTypes[inputType].display
    : "Value";

  if (inputType === "float") {
    return <InputFieldWithFeedback name={name} label={label} />;
  } else {
    const options = possibleTypes[inputType].options.map((x) => ({
      display: x.display,
      value: x.id,
    }));
    options.sort((a, b) => (a.display < b.display ? -1 : 1));

    return options.length > 40 ? (
      <TypeaheadFieldWithFeedback name={name} label={label} options={options} />
    ) : (
      <SelectFieldWithFeedback
        name={name}
        label={label}
        options={options}
        includeBlank
      />
    );
  }
};

const StructuredExpression: React.FC<StructuredExpressionProps> = ({
  suffix,
  possibleExpressions,
  possibleTypes,
  currentExpression,
}) => {
  return (
    <div>
      {possibleExpressions.map((exp, i) => (
        <BootstrapForm.Group key={i}>
          <BootstrapForm.Label>{exp.display}</BootstrapForm.Label>
          <Field
            type="radio"
            component="input"
            name={`expression-${suffix}`}
            value={exp.id}
          />
        </BootstrapForm.Group>
      ))}
      {currentExpression ? (
        <div>
          {currentExpression.input.map((inputType, i) => (
            <InputField
              key={i}
              inputType={inputType}
              possibleTypes={possibleTypes}
              suffix={suffix + "-" + i}
            />
          ))}
        </div>
      ) : null}
    </div>
  );
};

export const convertFormDataToConfig = (formData: any) => {
  const processExpression = (suffix: string) => {
    return {
      id: formData[`expression-${suffix}`],
      values: Object.keys(formData)
        .filter((x) => x.startsWith(`values-${suffix}`))
        .sort()
        .map((x) => formData[x]),
    };
  };

  const expression1 = processExpression("1");
  const expression2 = processExpression("2");
  return {
    id: "greater_than", // Greater than is hard coded for the time being.
    values: [expression1, expression2],
  };
};

export interface Props {
  options: StructuredPropOptions;
  onSubmit: (data: any) => void;
}

const StructuredPropForm: React.FC<Props> = ({ onSubmit, options }) => {
  const possibleExpressions = Object.keys(options.expressions)
    .map((key) => ({
      id: key,
      ...options.expressions[key],
    }))
    .filter((x) => x.output === "float");

  return (
    <Form
      onSubmit={(data: any) => {
        onSubmit({
          config: convertFormDataToConfig(data),
          prop_type: "str",
        });
      }}
      render={({ handleSubmit, values }) => {
        return (
          <BootstrapForm
            className="text-left"
            onSubmit={handleSubmit}
            id="structured-prop-form"
          >
            <h5 className="binary text-left">Will: </h5>
            <h6 className="special-link small text-left">Choose one below</h6>
            <StructuredExpression
              suffix="1"
              possibleExpressions={possibleExpressions}
              possibleTypes={options.types}
              currentExpression={options.expressions[values["expression-1"]]}
            />
            <h5 className="binary text-left">be greater than: </h5>
            <h6 className="special-link small text-left">Choose one below</h6>
            <StructuredExpression
              suffix="2"
              possibleExpressions={possibleExpressions}
              possibleTypes={options.types}
              currentExpression={options.expressions[values["expression-2"]]}
            />
            <Button type="submit" className="w-100 bet-button">
              Add Prop
            </Button>
          </BootstrapForm>
        );
      }}
    />
  );
};
export default StructuredPropForm;
