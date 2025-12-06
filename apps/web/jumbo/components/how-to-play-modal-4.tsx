import { faShare } from "@fortawesome/pro-solid-svg-icons";
import { faUsers } from "@fortawesome/pro-solid-svg-icons";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import moment from "moment";
import React from "react";
import Button from "react-bootstrap/Button";
import Container from "react-bootstrap/Container";
import Modal from "react-bootstrap/Modal";
import { LinkContainer } from "react-router-bootstrap";
import { Link } from "react-router-dom";

import { GameTimeDisplay } from "jumbo/components/shared/game-time-display";

import ShareButtonLong from "./share-button-long";
import StatefulModal from "./stateful-modals";

const HowToPlayModal4: React.FC = () => {
  return (
    <StatefulModal modalId="how-to-play-6qwe2" storageType="session">
      <Modal.Header className="jumbo-card-shop-header modal-center" closeButton>
        <Modal.Title className="modal-center"></Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <div className="binary text-left" style={{ marginTop: 5 }}>
          <div className="text-left">
            <FontAwesomeIcon size="2x" className="nav-color" icon={faShare} />
            <h2 className="binary" style={{ marginBottom: 10, marginTop: 15 }}>
              Refer a Friend, Earn $5
            </h2>
          </div>
          <br />
          <div className="lobbytext binary">
            <b>NEW:</b> Invite a friend to make their picks on any Wager Town
            game and you'll both earn $5 after they sign up. <br />
            <br />
            Just tap&nbsp;&nbsp;
            <b>
              <FontAwesomeIcon className="binary" icon={faShare} />
              &nbsp;&nbsp;Share
            </b>
            &nbsp;&nbsp;on any game to send a personalized invitation to friends
            and family. Players are limited to 2 referrals per week (for a
            maximum of $10).
            <br />
            <br />
            Happy wagering!
          </div>
          <br />
          <div className="text-left" style={{ marginTop: 0 }}>
            <div className="lobbytext binary">
              <br />
            </div>
          </div>
        </div>
      </Modal.Body>
    </StatefulModal>
  );
};

export default HowToPlayModal4;
