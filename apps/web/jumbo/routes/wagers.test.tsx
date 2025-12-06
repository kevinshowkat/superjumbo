import { shallow } from "enzyme";
import React from "react";
import moment from "moment-timezone";

import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { WagersRoute } from "./wagers";

describe("WagersRoute", () => {
  test("matches snapshot", () => {
    expect(
      shallow(<WagersRoute {...CONNECTED_ROUTE_PROPS} />)
    ).toMatchSnapshot();
  });

  test("does not display message when wagers present", () => {
    expect(
      shallow(<WagersRoute {...CONNECTED_ROUTE_PROPS} />).find(
        "#no-wagers-warning"
      ).length
    ).toEqual(0);
  });
});
