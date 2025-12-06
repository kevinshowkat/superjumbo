import { shallow } from "enzyme";
import moment from "moment";
import React from "react";

import { GAME } from "jumbo/testing/data";
import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { groupGames, HomeRoute } from "./home";

describe("HomeRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<HomeRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});

describe("groupGames", () => {
  test("separates out active and completed games", () => {
    const currentTime = moment("2019-12-21T00:00:00Z");
    const activeGame = { ...GAME, end_time: "2019-12-31T00:00:00Z" };
    const completedGame = { ...GAME, end_time: "2019-12-19T00:00:00Z" };
    const games = [activeGame, completedGame];

    const { activeGames, completedGames } = groupGames(currentTime, games);

    expect(activeGames).toEqual([activeGame]);
    expect(completedGames).toEqual([completedGame]);
  });
});
