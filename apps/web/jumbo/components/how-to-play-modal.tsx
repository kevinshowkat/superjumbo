import { faHandshakeAlt } from "@fortawesome/pro-solid-svg-icons";
import { faCalendarWeek } from "@fortawesome/pro-solid-svg-icons";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import React from "react";
import Button from "react-bootstrap/Button";
import Container from "react-bootstrap/Container";
import Modal from "react-bootstrap/Modal";
import { LinkContainer } from "react-router-bootstrap";
import { Link } from "react-router-dom";

import ShareButton from "./share-button";
import StatefulModal from "./stateful-modals";

const HowToPlayModal = () => {
  return (
    <StatefulModal modalId="how-to-play" storageType="permanent" linkText="*">
      <Modal.Header className="jumbo-card-shop-header modal-center" closeButton>
        <Modal.Title className="modal-center"></Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <br />
        <div className="text-center">
          <FontAwesomeIcon className="nav-love h2" icon={faCalendarWeek} />
        </div>
        <div className="text-center" style={{ paddingTop: 5 }}>
          <h2
            className="text-center titlecenter nav-love"
            style={{ paddingTop: 5 }}
          >
            <b>
              Your week has started.
              <br />
            </b>
          </h2>
          <br />
          <div className="nav-color-dull small-details-text">
            Here's how Wager Town works:
          </div>
        </div>
        <br />
        <span className="text-left titlecenter">
          <ol style={{ paddingTop: 5 }}>
            <li className="binary" style={{ marginTop: 5 }}>
              <b>
                Hit the <b className="td-promo">Cashout Goal</b> to win cash.
              </b>
              <div className="nav-color-dull small">
                Players have until the end of the week to hit the goal.
              </div>
            </li>
            <li className="binary" style={{ marginTop: 10 }}>
              <b>Find smart bets, avoid bad bets</b>
              <div className="nav-color-dull small">
                Incorrect bets subtract from your balance.
              </div>
            </li>

            <li className="binary" style={{ marginTop: 10 }}>
              <b>
                Look for <b className="red-text">hard questions</b>
              </b>
              <div className="nav-color-dull small">
                These questions are highly contested by our players!
              </div>
            </li>
          </ol>
          <br />
        </span>
      </Modal.Body>
    </StatefulModal>
  );
};

export default HowToPlayModal;
