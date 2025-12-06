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

export interface Props {
  game: Game;
  stats?: Map<string, number>;
  user?: JumboUser;
  userStats?: Map<string, number>;
  username?: string;
}

const HowToPlayModal2: React.FC<Props> = ({
  game,
  user,
  stats,
  userStats,
  username,
}) => {
  return (
    <StatefulModal modalId="how-to-play-52" storageType="session">
      <Modal.Header className="jumbo-card-shop-header modal-center" closeButton>
        <Modal.Title className="modal-center"></Modal.Title>
      </Modal.Header>
      <Modal.Body>
        {game !== undefined ? (
          <div className="binary text-left" style={{ marginTop: 5 }}>
            <div className="text-left">
              <FontAwesomeIcon size="2x" className="nav-color" icon={faShare} />
              <h2
                className="binary"
                style={{ marginBottom: 10, marginTop: 15 }}
              >
                Refer a Friend, Earn $5
              </h2>
            </div>
            <br />
            <div className="text-left" style={{ marginTop: 0 }}>
              <div className="lobbytext binary">
                Nice work! Share the love - invite a friend to make their picks
                on {game.name} and you'll both earn $5 after they sign up:
                <br />
                <b className="text-center">
                  <div className="text-center" style={{ paddingTop: 30 }}>
                    <Button className="pink-button w-100 text-center">
                      <ShareButtonLong
                        game={game}
                        link={`${window.location.protocol}//${window.location.hostname}/game/${game.id}/play?referred_by=${username}`}
                      ></ShareButtonLong>
                    </Button>
                  </div>
                </b>
                <div
                  className="play-header nav-color-dull small"
                  style={{ paddingTop: 20 }}
                >
                  {stats ? (
                    <b>
                      <b>
                        <FontAwesomeIcon icon={faUsers} />
                        &nbsp;&nbsp;
                        {(stats.get("num_players") || 0).toLocaleString()}{" "}
                      </b>
                    </b>
                  ) : null}
                  <GameTimeDisplay endTime={game.end_time} />
                  &nbsp;left
                </div>
              </div>
            </div>
          </div>
        ) : null}
      </Modal.Body>
    </StatefulModal>
  );
};

export default HowToPlayModal2;
