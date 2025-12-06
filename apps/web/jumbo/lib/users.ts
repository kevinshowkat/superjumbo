import { SelectOption } from "jumbo/components/forms/fields/select-field-with-feedback";

import { API_ROOT } from "./constants";

export const getUserNamesAsSelectOptions = async (
  query: string
): Promise<SelectOption[]> => {
  const response = await fetch(`${API_ROOT}/users?username__contains=${query}`);
  const users = await response.json();
  return users.map((user: any) => ({
    display: user.username,
    value: "" + user.id,
  }));
};
