import { shallow } from "enzyme";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { LeaderboardRoute } from "./leaderboard";

describe("LeaderboardRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<LeaderboardRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
