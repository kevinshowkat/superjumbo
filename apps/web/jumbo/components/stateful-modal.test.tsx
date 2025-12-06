import { mount } from "enzyme";
import React from "react";
import Modal from "react-bootstrap/Modal";

import StatefulModal from "./stateful-modals";

describe("StatefulModal", () => {
  it("auto shows", () => {
    const wrapper = mount(
      <StatefulModal modalId="foo" storageType="permanent" />
    );
    expect(wrapper.find(Modal).prop("show")).toBeTruthy();
  });

  it("does not auto show if it has shown in the past", () => {
    localStorage["jumbo-modal-foo"] = "1";

    const wrapper = mount(
      <StatefulModal modalId="foo" storageType="permanent" />
    );
    expect(wrapper.find(Modal).prop("show")).toBeFalsy();
  });
});
