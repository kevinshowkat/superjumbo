import { createResource } from "redux-rest-resource";

import { API_ROOT } from "jumbo/lib/constants";

export const { types, actions, rootReducer } = createResource({
  name: "userProfile",
  url: `${API_ROOT}/user_profiles/:id`,
});
