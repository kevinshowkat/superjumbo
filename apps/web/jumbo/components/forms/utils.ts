import { FORM_ERROR } from "final-form";

const convertDjangoErrors = (errors: any) => {
  return { ...errors, [FORM_ERROR]: errors.non_field_errors };
};

export { convertDjangoErrors };
