import { faCloudDownloadAlt } from "@fortawesome/pro-solid-svg-icons";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import moment, { Moment } from "moment";
import React from "react";
import Button from "react-bootstrap/Button";
import Modal from "react-bootstrap/Modal";
import { LinkContainer } from "react-router-bootstrap";

import StatefulModal from "./stateful-modals";

const UpsellModal3: React.FC = () => {
  return (
    <StatefulModal
      modalId="pro-tipz"
      storageType="permanent"
      linkText="Having trouble? Tap here to install manually."
    >
      <Modal.Header className="upsell-header" closeButton></Modal.Header>
      <Modal.Body className="upsell-body">
        <div className="nav-color-dull text-center small">PRO TIP</div>
        <h2
          className="text-center titlecenter binary"
          style={{ paddingTop: 20 }}
        >
          <b>
            <div
              style={{ paddingTop: 15, paddingBottom: 15 }}
              className="binary"
            >
              Install the app in seconds.*
            </div>
          </b>
        </h2>

        <div
          className="text-left"
          style={{ paddingTop: 10, paddingBottom: 10 }}
        ></div>
        <div className="nav-color lobbytext">
          *Coming to us via Facebook or Instagram? You'll need to close this
          window and go to <b>wager.town</b> in your browser first, then follow
          the steps below.
        </div>
        <br />
        <div className="text-left binary" style={{ paddingTop: 5 }}>
          <ul style={{ paddingTop: 0 }}>
            <li style={{ paddingTop: 5 }}>
              <b className="binary">Safari:</b> click the Share button (bottom
              center) and select "Add to Home Screen."
            </li>
            <li style={{ paddingTop: 15 }}>
              <b className="binary">Chrome:</b> click the Menu button (3 dots in
              upper right) and select "Add to homescreen."
            </li>
          </ul>
          <br />

          <br />
          <br />
        </div>
      </Modal.Body>
    </StatefulModal>
  );
};

export default UpsellModal3;
