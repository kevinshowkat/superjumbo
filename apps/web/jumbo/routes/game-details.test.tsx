import { shallow } from "enzyme";
import React from "react";

import { GAME_SCORE, USER } from "jumbo/testing/data";
import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { GameDetailsRoute } from "./game-details";

describe("GameDetailsRoute", () => {
  let store: any;

  beforeEach(() => {
    store = { ...CONNECTED_ROUTE_PROPS.store };
  });

  test("matches snapshot", () => {
    const wrapper = shallow(
      <GameDetailsRoute {...CONNECTED_ROUTE_PROPS} store={store} />
    );
    expect(wrapper).toMatchSnapshot();
  });

  test("matches snapshot with no props", () => {
    store.games.item.props = [];
    const wrapper = shallow(
      <GameDetailsRoute {...CONNECTED_ROUTE_PROPS} store={store} />
    );
    expect(wrapper).toMatchSnapshot();
  });

  test("matches snapshot without being game owner", () => {
    store.users.currentUser = undefined;
    const wrapper = shallow(
      <GameDetailsRoute {...CONNECTED_ROUTE_PROPS} store={store} />
    );
    expect(wrapper).toMatchSnapshot();
  });

  describe("with scores", () => {
    beforeEach(() => {
      store.games.item.game_scores = [GAME_SCORE];
      store.games.item.is_scored = true;
    });

    test("with a group score", () => {
      const wrapper = shallow(
        <GameDetailsRoute {...CONNECTED_ROUTE_PROPS} store={store} />
      );
      expect(wrapper).toMatchSnapshot();
    });

    // test("with multiple scores, they are sorted by score descending", () => {
    //   store.games.item.game_scores = [
    //     { ...GAME_SCORE, user: USER, group: null, score: 12 },
    //     { ...GAME_SCORE, score: 15 },
    //   ];
    //   const wrapper = shallow(
    //     <GameDetailsRoute {...CONNECTED_ROUTE_PROPS} store={store} />
    //   );
    //   expect(wrapper).toMatchSnapshot();
    // });

    // test("with a single user score", () => {
    //   store.games.item.game_scores = [
    //     { ...GAME_SCORE, user: USER, group: null },
    //   ];
    //   const wrapper = shallow(
    //     <GameDetailsRoute {...CONNECTED_ROUTE_PROPS} store={store} />
    //   );
    //   expect(wrapper).toMatchSnapshot();
    // });

    test("with a malformed score", () => {
      store.games.item.game_scores = [
        { ...GAME_SCORE, user: null, group: null },
      ];
      const wrapper = shallow(
        <GameDetailsRoute {...CONNECTED_ROUTE_PROPS} store={store} />
      );
      expect(wrapper).toMatchSnapshot();
    });
  });
});
