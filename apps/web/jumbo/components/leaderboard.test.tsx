import { shallow } from "enzyme";
import React from "react";

import Leaderboard from "jumbo/components/leaderboard";
import { USER } from "jumbo/testing/data";

describe("Leaderboard", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(
      <Leaderboard leaderboard={[{ user: USER, score: 100 }]} />
    );
  });

  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
