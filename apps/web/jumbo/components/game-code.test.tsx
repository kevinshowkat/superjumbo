import { shallow } from "enzyme";
import React from "react";

import GameCode from "jumbo/components/game-code";
import { GAME } from "jumbo/testing/data";

describe("GameCode", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(
      <GameCode game={GAME} submitGameCode={() => undefined} />
    );
  });
  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
