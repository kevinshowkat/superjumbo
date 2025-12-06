import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { GroupGameDetailsRoute } from "./group-game-details";

describe("GroupGameDetailsRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(
      <GroupGameDetailsRoute {...CONNECTED_ROUTE_PROPS} />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
