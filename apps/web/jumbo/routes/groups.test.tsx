import { shallow } from "enzyme";
import React from "react";

import { GROUP } from "jumbo/testing/data";
import { CONNECTED_ROUTE_PROPS } from "jumbo/testing/routes";

import { GroupsRoute } from "./groups";

describe("GroupsRoute", () => {
  test("matches snapshot", () => {
    const wrapper = shallow(<GroupsRoute {...CONNECTED_ROUTE_PROPS} />);
    expect(wrapper).toMatchSnapshot();
  });

  test("shows nearby teams", () => {
    const store = { ...CONNECTED_ROUTE_PROPS.store };
    store.groups.items = [GROUP];
    store.location = {
      location: {
        coords: {
          latitude: 10,
          longitude: 10,
        },
      },
    } as any;
    const wrapper = shallow(
      <GroupsRoute {...CONNECTED_ROUTE_PROPS} store={store} />
    );
    expect(wrapper).toMatchSnapshot();
  });
});
