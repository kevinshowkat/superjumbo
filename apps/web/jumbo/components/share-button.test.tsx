import { shallow } from "enzyme";
import React from "react";

import ShareButton from "jumbo/components/share-button";
import { GAME, GROUP } from "jumbo/testing/data";

describe("ShareButton", () => {
  let wrapper: any;
  beforeEach(() => {
    wrapper = shallow(
      <ShareButton game={{ ...GAME }} link="http://example.com" />
    );
  });
  test("matches snapshot", () => {
    expect(wrapper).toMatchSnapshot();
  });
});
