import { faCloudDownloadAlt } from "@fortawesome/pro-solid-svg-icons";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import moment, { Moment } from "moment";
import React from "react";
import Button from "react-bootstrap/Button";
import Modal from "react-bootstrap/Modal";
import { LinkContainer } from "react-router-bootstrap";

import StatefulModal from "./stateful-modals";

const UpsellModal4: React.FC = () => {
  return (
    <StatefulModal modalId="pro-tipz" storageType="permanent">
      <Modal.Header className="upsell-header" closeButton></Modal.Header>
      <Modal.Body className="upsell-body">
        <div className="nav-color-dull text-center small">PRO TIP</div>
        <h3
          className="text-center titlecenter binary"
          style={{ paddingTop: 20 }}
        >
          <FontAwesomeIcon
            className="spinner-pink h2"
            icon={faCloudDownloadAlt}
          />

          <b>
            <div
              style={{ paddingTop: 15, paddingBottom: 15 }}
              className="binary"
            >
              Don't miss out - install the app in seconds.
            </div>
          </b>
        </h3>

        <div
          className="text-left"
          style={{ paddingTop: 10, paddingBottom: 10 }}
        >
          <span className="binary">
            Installing takes almost no storage and lets you see your balance
            instantly. Here's how to do it:
          </span>
          <br />
        </div>
        <div className="text-left binary" style={{ paddingTop: 5 }}>
          <ul style={{ paddingTop: 0 }}>
            <li style={{ paddingTop: 5 }}>
              <b className="spinner-pink">Chrome users:</b> click the Menu
              button (3 dots in upper right) and select "Add to homescreen."
            </li>
            <li style={{ paddingTop: 5 }}>
              <b className="spinner-pink">Safari users:</b> click the Share
              button (bottom center) and select "Add to Home Screen."
            </li>
          </ul>
          *Coming to us via Facebook or Instagram? You'll need to exit either
          app and go to <b>wager.town</b> in your browser first, then follow the
          above steps.
          <br />
          <br />
        </div>
      </Modal.Body>
    </StatefulModal>
  );
};

export default UpsellModal4;
