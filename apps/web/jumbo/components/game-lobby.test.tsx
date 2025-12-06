import { shallow } from "enzyme";
import MockDate from "mockdate";
import React from "react";

import GameLobby from "jumbo/components/game-lobby";
import { GAME, USER } from "jumbo/testing/data";

describe("GameLobby", () => {
  let wrapper: any;

  beforeEach(() => {
    MockDate.set("2019-12-30T00:00:00Z");
  });

  afterEach(() => {
    MockDate.reset();
  });

  describe("without a user", () => {
    beforeEach(() => {
      wrapper = shallow(<GameLobby game={GAME} />);
    });
    test("matches snapshot", () => {
      expect(false).toMatchSnapshot();
    });
  });

  describe("with a user", () => {
    beforeEach(() => {
      wrapper = shallow(<GameLobby game={GAME} user={USER} />);
    });
    test("matches snapshot", () => {
      expect(wrapper).toMatchSnapshot();
    });
  });
});
