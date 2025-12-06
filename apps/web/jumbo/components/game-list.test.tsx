import { shallow } from "enzyme";
import MockDate from "mockdate";
import moment from "moment";
import React from "react";

import GameList, { sortGames } from "jumbo/components/game-list";
import { GAME } from "jumbo/testing/data";

describe("sortGames", () => {
  test("orders games from most recent to least recent, with scored games at the top", () => {
    const currentTime = moment("2020-01-01T00:00:00Z");

    const newScored = {
      ...GAME,
      end_time: "2019-12-31T10:00:00Z",
      is_scored: true,
    };
    const oldScored = {
      ...GAME,
      end_time: "2019-12-30T00:00:00Z",
      is_scored: true,
    };
    const oldUnscored = {
      ...GAME,
      end_time: "2019-12-30T10:00:00Z",
      is_scored: false,
    };
    const newUnscored = {
      ...GAME,
      end_time: "2019-12-31T00:00:00Z",
      is_scored: false,
    };

    const unsortedList = [oldScored, newUnscored, oldUnscored, newScored];
    expect(sortGames(currentTime, unsortedList)).toEqual([
      newScored,
      oldScored,
      newUnscored,
      oldUnscored,
    ]);
  });
});

describe("GameList", () => {
  let wrapper: any;

  describe("basic rendering", () => {
    beforeEach(() => {
      wrapper = shallow(<GameList games={[GAME]} />);
    });

    test("matches snapshot", () => {
      expect(wrapper).toMatchSnapshot();
    });
  });

  describe("sorting", () => {
    let game1: Game;
    let game2: Game;
    let game3: Game;
    let game4: Game;
    let game5: Game;
    beforeEach(() => {
      MockDate.set("2019-01-01T04:00:00Z");
      game1 = { ...GAME, end_time: "2019-01-01T00:00:00Z" };
      game2 = { ...GAME, end_time: "2019-01-01T02:00:00Z" };
      game3 = { ...GAME, end_time: "2019-01-01T06:00:00Z" };
      game4 = { ...GAME, end_time: "2019-01-01T08:00:00Z" };
      game5 = { ...GAME, end_time: "2019-01-01T08:00:00Z" };
      wrapper = shallow(
        <GameList games={[game1, game2, game3, game4, game5]} />
      );
    });

    afterEach(() => {
      MockDate.reset();
    });

    test("matches snapshot", () => {
      expect(wrapper).toMatchSnapshot();
    });

    test("sorts games according to end time", () => {
      const differentOrder = shallow(
        <GameList games={[game5, game3, game1, game4, game2]} />
      );
      expect(wrapper).toEqual(differentOrder);
    });
  });
});
