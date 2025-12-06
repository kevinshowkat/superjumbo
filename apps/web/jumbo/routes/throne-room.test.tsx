import { shallow } from "enzyme";
import MockDate from "mockdate";
import React from "react";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { ThroneRoomRoute } from "./throne-room";

describe("ThroneRoomRoute", () => {
  beforeEach(() => {
    MockDate.set("2020-06-01T00:00");
  });

  test("matches snapshot", () => {
    const wrapper = shallow(<ThroneRoomRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });
});
