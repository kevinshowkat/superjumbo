import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { UserSettingsRoute } from "./user-settings";

describe("UserSettingsRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<UserSettingsRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
