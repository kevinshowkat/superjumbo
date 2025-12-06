import { faHandshakeAlt } from "@fortawesome/pro-solid-svg-icons";
import { faUser } from "@fortawesome/pro-solid-svg-icons";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import moment from "moment";
import React from "react";
import Button from "react-bootstrap/Button";
import Container from "react-bootstrap/Container";
import Modal from "react-bootstrap/Modal";
import { LinkContainer } from "react-router-bootstrap";
import { Link } from "react-router-dom";

import { GameTimeDisplay } from "jumbo/components/shared/game-time-display";

import StatefulModal from "./stateful-modals";

export interface Props {
  username: string;
}

const HowToPlayModal3: React.FC<Props> = ({ username }) => {
  return (
    <StatefulModal modalId="how-to-play-new-new" storageType="permanent">
      <Modal.Header className="jumbo-card-shop-header modal-center" closeButton>
        <Modal.Title className="modal-center"></Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <span className="text-left titlecenter">
          <div
            className="nav-love details-text text-center"
            style={{ paddingTop: 5 }}
          >
            <div className="big-wager-text">
              <div className="text-center">
                <FontAwesomeIcon
                  className="wager"
                  size="2x"
                  icon={faHandshakeAlt}
                />

                <div className="text-center">
                  <div
                    className="wager"
                    style={{ marginBottom: 5, marginTop: 15 }}
                  >
                    <b>Your picks are in&nbsp;</b>
                  </div>
                </div>
                <div className="text-center">
                  <div
                    className="even-duller small-host-text"
                    style={{ marginBottom: 15 }}
                  >
                    Here's what's next
                  </div>
                </div>
              </div>
            </div>
          </div>
          <ol style={{ paddingTop: 10 }}>
            <li className="binary details-text" style={{ marginTop: 10 }}>
              Don't leave money on the table — keep playing!
              <div
                className="even-duller small-host-text"
                style={{ marginTop: 8 }}
              >
                Wager Town players get 100¢ free per game.
              </div>
            </li>
            <li className="binary details-text" style={{ marginTop: 25 }}>
              When you're ready, add your PayPal email
              <div
                className="even-duller small-host-text"
                style={{ marginTop: 8 }}
              >
                We'll eventually need it to send you any cash won.
              </div>
            </li>
          </ol>
          <br />
        </span>
        <br />
        <br />
      </Modal.Body>
    </StatefulModal>
  );
};

export default HowToPlayModal3;
