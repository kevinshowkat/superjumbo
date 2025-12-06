import { shallow } from "enzyme";
import React from "react";

import { GAME } from "jumbo/testing/data";

import GradeGameForm from "./grade-game-form";

describe("GradeGameForm", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(
      <GradeGameForm onSubmit={() => undefined} game={GAME} />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
