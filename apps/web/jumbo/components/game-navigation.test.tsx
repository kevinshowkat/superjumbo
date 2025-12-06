import { shallow } from "enzyme";
import React from "react";

import GameNavigation from "jumbo/components/game-navigation";
import { GAME, PROP } from "jumbo/testing/data";

describe("GameNavigation", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(<GameNavigation game={GAME} current={PROP} />);
  });
  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
