import { shallow } from "enzyme";
import React from "react";

import UserList from "jumbo/components/user-list";
import { USER } from "jumbo/testing/data";

describe("UserList", () => {
  let wrapper: any;
  test("matches snapshot without controls", () => {
    wrapper = shallow(<UserList users={[USER]} />);
    expect(wrapper).toMatchSnapshot();
  });

  describe("with controls", () => {
    test("with addUser", () => {
      wrapper = shallow(<UserList users={[USER]} addUser={() => undefined} />);
      expect(wrapper).toMatchSnapshot();
    });

    test("with removeUser", () => {
      wrapper = shallow(
        <UserList users={[USER]} removeUser={() => undefined} />
      );
      expect(wrapper).toMatchSnapshot();
    });
  });
});
