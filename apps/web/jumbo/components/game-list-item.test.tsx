import { shallow } from "enzyme";
import MockDate from "mockdate";
import React from "react";

import GameListItem from "jumbo/components/game-list-item";
import { GAME, GROUP } from "jumbo/testing/data";

describe("GameListItem", () => {
  let wrapper: any;

  beforeEach(() => {
    MockDate.set("2019-01-01T00:00:00Z");
  });

  afterEach(() => {
    MockDate.reset();
  });

  describe("with an end time", () => {
    beforeEach(() => {
      wrapper = shallow(
        <GameListItem game={{ ...GAME, end_time: "2019-01-01T08:00:00Z" }} />
      );
    });

    afterEach(() => {
      MockDate.reset();
    });

    test("matches snapshot", () => {
      expect(wrapper).toMatchSnapshot();
    });
  });

  describe("if owned by a bar", () => {
    beforeEach(() => {
      wrapper = shallow(<GameListItem game={{ ...GAME, bar_owned: true }} />);
    });

    test("matches snapshot", () => {
      expect(wrapper).toMatchSnapshot();
    });
  });

  describe("with a prize", () => {
    beforeEach(() => {
      wrapper = shallow(
        <GameListItem game={{ ...GAME, prize: "1st place: $1,000,000" }} />
      );
    });

    test("matches snapshot", () => {
      expect(wrapper).toMatchSnapshot();
    });
  });
  describe("after scoing", () => {
    test("matches snapshot", () => {
      wrapper = shallow(
        <GameListItem
          game={{
            ...GAME,
            game_scores: [{ score: 50, id: 1, group: GROUP }],
            is_scored: true,
          }}
        />
      );
      expect(wrapper).toMatchSnapshot();
    });

    test("matches snapshot with large point difference", () => {
      wrapper = shallow(
        <GameListItem
          game={{
            ...GAME,
            game_scores: [
              { score: 5, id: 1, group: GROUP },
              { score: 50, id: 2, group: GROUP },
            ],
            is_scored: true,
          }}
        />
      );
      expect(wrapper).toMatchSnapshot();
    });
  });
});
