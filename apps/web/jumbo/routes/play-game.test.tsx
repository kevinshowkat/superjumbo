import { shallow } from "enzyme";
import MockDate from "mockdate";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { PlayGameRoute } from "./play-game";

describe("PlayGameRoute", () => {
  beforeEach(() => {
    MockDate.set("2019-12-01T00:00:00Z");
  });

  afterEach(() => {
    MockDate.reset();
  });

  test("matches snapshot", () => {
    const wrapper = shallow(<PlayGameRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
