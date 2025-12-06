import { mount } from "enzyme";
import MockDate from "mockdate";
import moment from "moment";
import React from "react";

import { GameTimeDisplay } from "jumbo/components/shared/game-time-display";

describe("GameTimeDisplay", () => {
  let wrapper: any;
  const end = moment().add(32, "days").format();

  beforeEach(() => {
    MockDate.set("2019-01-01T00:00:00Z");
    jest.useFakeTimers();
    jest.advanceTimersByTime(1000);
    wrapper = mount(<GameTimeDisplay endTime="2019-01-01T00:00:00Z" />);
  });

  afterEach(() => {
    MockDate.reset();
    wrapper.unmount();
  });

  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });

  test("game has 1 month left", () => {
    wrapper.setProps({ endTime: "2019-03-01T00:00:00Z" });
    expect(wrapper.text()).toMatch(/1 mo/);
  });

  test("game has 2 days left", () => {
    wrapper.setProps({ endTime: "2019-01-03T00:00:00Z" });
    expect(wrapper.text()).toMatch(/2 days/);
  });
});
