import { faEnvelope } from "@fortawesome/free-solid-svg-icons";
import { faSms } from "@fortawesome/free-solid-svg-icons";
import { faShare } from "@fortawesome/pro-solid-svg-icons";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import React from "react";
import Button from "react-bootstrap/Button";
import Form from "react-bootstrap/Form";
import Modal from "react-bootstrap/Modal";

import {
  FacebookShare,
  TwitterShare,
  WhatsappShare,
} from "./social-share-buttons-4";

export interface Props {
  game: Game;
  stats: string;
  link: string;
  renderButton?: (onClick: () => void) => JSX.Element;
}

export interface State {
  showModal: boolean;
  linkCopied: boolean;
}

/** Supports native webshare or modal fallback. */
class ShareResults extends React.Component<Props, State> {
  constructor(props: Props) {
    super(props);

    this.state = {
      linkCopied: false,
      showModal: false,
    };
  }
  public render() {
    const title = `I just won $${this.props.stats} wagering on ${this.props.game.name} on Wager Town`;
    const body = `I just won $${this.props.stats} on Wager Town! It's a free betting game I think you'd like, check it out: https://wager.town/`;
    const shareResults = this.props.renderButton ? (
      this.props.renderButton(this.handleClick)
    ) : (
      <div className="nav-color" onClick={this.handleClick}>
        <b className="details-text"> Share</b>
      </div>
    );
    return (
      <>
        {shareResults}
        <Modal
          className="modal-dialog-custom"
          show={this.state.showModal}
          onHide={this.handleModalClose}
        >
          <Modal.Header closeButton></Modal.Header>
          <Modal.Body
            style={{
              flexDirection: "row",
              justifyContent: "center",
            }}
          >
            <div
              style={{ marginBottom: 10 }}
              className="text-center binary small"
            >
              <b>Tell your friends how you did!</b>
            </div>
            <br />
            <span
              style={{
                alignItems: "center",
                display: "flex",
                flexDirection: "row",
                justifyContent: "center",
                marginBottom: "20px",
                marginLeft: "10px",
              }}
            >
              <TwitterShare
                game={this.props.game}
                stats={this.props.stats}
                gameUrl={`http://wager.town/`}
              />
              &nbsp;&nbsp;&nbsp;&nbsp;
              <FacebookShare
                game={this.props.game}
                stats={this.props.stats}
                gameUrl={`http://wager.town/`}
              />
              &nbsp;&nbsp;&nbsp;&nbsp;
              <WhatsappShare
                game={this.props.game}
                stats={this.props.stats}
                gameUrl={`http://wager.town/`}
              />
              &nbsp;&nbsp;&nbsp;&nbsp;
              <span className="text-center">
                <a href={`sms:?body=${encodeURI(body)}`}>
                  <Button className="bet-button">
                    <span className="binary">
                      <FontAwesomeIcon
                        size="2x"
                        className="td-promo"
                        icon={faSms}
                      />
                    </span>
                  </Button>
                </a>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                <a
                  href={`mailto:?subject=${encodeURI(title)}&body=${encodeURI(
                    body
                  )}`}
                >
                  <Button className="bet-button">
                    <span className="binary">
                      <FontAwesomeIcon
                        size="2x"
                        className="spinner-pink"
                        icon={faEnvelope}
                      />
                    </span>
                  </Button>
                </a>
                <br />
              </span>
            </span>
          </Modal.Body>
        </Modal>
      </>
    );
  }

  private handleClick = () => {
    if ((navigator as any).share) {
      (navigator as any).share({
        text: `I just won $${this.props.stats} on Wager Town! It's a free betting game I think you'd like, check it out:`,
        title: `I just won $${this.props.stats} on Wager Town! It's a free betting game I think you'd like, check it out: https://wager.town/`,
        url: `https://wager.town/`,
      });
    } else {
      this.setState({ showModal: true });
    }
  };

  private handleModalClose = () => {
    this.setState({ showModal: false });
  };

  private copyLink = async () => {
    await navigator.clipboard.writeText(this.props.link);
    this.setState({ linkCopied: true });
  };
}

export default ShareResults;
