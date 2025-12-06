import { shallow } from "enzyme";
import MockDate from "mockdate";
import React from "react";

import GameForm from "./game-form";

describe("GameForm", () => {
  beforeEach(() => {
    MockDate.set("2019-01-01T00:00:00Z");
  });

  afterEach(() => {
    MockDate.reset();
  });
  test("matches snapshot", () => {
    const wrapper = shallow(
      <GameForm
        onSubmit={() => undefined}
        allowCode={false}
        allowPrize={false}
      />
    );
    expect(wrapper).toMatchSnapshot();
  });

  test("with code", () => {
    const wrapper = shallow(
      <GameForm onSubmit={() => undefined} allowCode={true} allowPrize={true} />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
