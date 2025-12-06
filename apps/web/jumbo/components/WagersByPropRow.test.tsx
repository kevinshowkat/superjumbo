import { shallow } from "enzyme";
import React from "react";

import { WagersByPropRow } from "../components/WagersByPropRow";
import { toWagersByProps } from "../routes/game";

describe("WagersByPropRow", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(
      <WagersByPropRow
        prop={{
          evaluation_details: "",
          id: 1,
          multiplier: 0,
          prompt: "Prompt",
          result: null,
          user: { id: 1, profile: [Object], username: "test_user" },
        }}
        wagers={{
          1: { amount: 20, id: 1, prediction: true, prop: 1, user: 1 },
        }}
        userIds={[1]}
      />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
