import { faCheck } from "@fortawesome/pro-solid-svg-icons";
import { faPollPeople } from "@fortawesome/pro-solid-svg-icons";
import { faUsersCrown } from "@fortawesome/pro-solid-svg-icons";
import { faEye } from "@fortawesome/pro-solid-svg-icons";
import { faBullseyeArrow } from "@fortawesome/pro-solid-svg-icons";
import { faClipboardCheck } from "@fortawesome/pro-solid-svg-icons";
import { faHeart } from "@fortawesome/pro-solid-svg-icons";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import moment from "moment";
import React from "react";
import Button from "react-bootstrap/Button";
import Modal from "react-bootstrap/Modal";
import { LinkContainer } from "react-router-bootstrap";

import { startCheckoutFlow } from "jumbo/lib/payments";

import StatefulModal from "./stateful-modals";

const UpsellModal2: React.FC = () => {
  return (
    <StatefulModal modalId="upgradez" storageType="session">
      <Modal.Header className="upsell-header" closeButton></Modal.Header>
      <Modal.Body className="upsell-body">
        <div className="nav-color-dull text-center navtext">OFFER</div>
        <h2
          className="text-center titlecenter binary wager"
          style={{ paddingTop: 25 }}
        >
          <FontAwesomeIcon className="wager h2" icon={faUsersCrown} />
          <br />
          <b>
            <div className="wager" style={{ paddingTop: 10 }}>
              Become a Pro
            </div>
          </b>
        </h2>{" "}
        <p
          className="nav-color text-center small-details-text"
          style={{ marginTop: 10 }}
        >
          Wager Town Pro's get:
        </p>
        <div className="text-left titlecenter" style={{ marginTop: 25 }}>
          <ul>
            <li className="binary" style={{ marginTop: 5 }}>
              <b>Full Standings Access</b>&nbsp;&nbsp;
              <FontAwesomeIcon className="wager" size="xs" icon={faCheck} />
              <div className="nav-color small">
                Track your rise on our weekly Standings
              </div>
            </li>
            <li className="binary" style={{ marginTop: 10 }}>
              <b>Advanced Prop Stats</b>&nbsp;&nbsp;
              <FontAwesomeIcon className="wager" size="xs" icon={faCheck} />
              <div className="nav-color small">
                See how the audience is wagering in real time
              </div>
            </li>
            <li className="binary" style={{ marginTop: 10 }}>
              <b>Upgraded Avatar</b>&nbsp;&nbsp;
              <FontAwesomeIcon className="wager" size="xs" icon={faCheck} />
              <div className="nav-color small">
                Show off your support for Wager Town
              </div>
            </li>
          </ul>
        </div>
        <div className="text-center">
          <Button
            className="w-50 play-button text-center modal-center"
            onClick={() => startCheckoutFlow(true)}
            style={{ marginTop: 20 }}
          >
            Become a Pro
          </Button>
          <div
            className="text-center titlecenter special-link"
            style={{ paddingTop: 15, paddingBottom: 15 }}
          >
            <div className="small nav-color-dull">
              3.99 / mo - cancel anytime
            </div>
          </div>
        </div>
      </Modal.Body>
    </StatefulModal>
  );
};

export default UpsellModal2;
