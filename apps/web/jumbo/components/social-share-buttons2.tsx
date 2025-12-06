import * as React from "react";
import {
  FacebookIcon,
  FacebookShareButton,
  RedditIcon,
  RedditShareButton,
  TwitterIcon,
  TwitterShareButton,
  WhatsappIcon,
  WhatsappShareButton,
} from "react-share";

interface TProps {
  gameUrl: string;
}

export const TwitterShare = ({ gameUrl }: TProps) => {
  const twitterProps = {
    style: {
      padding: "2px",
    },
    title: `I've been playing @WagerTownUSA, a free fantasy sports competition with cash prizes. Compete with me!:`,
    url: gameUrl,
  } as any;
  return (
    <div>
      <TwitterShareButton {...twitterProps}>
        <TwitterIcon size={40} round={true} crossOrigin="true" />
      </TwitterShareButton>
    </div>
  );
};

export const FacebookShare = ({ gameUrl }: TProps) => {
  const fbProps = {
    quote: `I've been playing Wager Town, a free fantasy sports competition with cash prizes. Compete with me!`,
    style: {
      padding: "2px",
    },
    url: gameUrl,
  } as any;
  return (
    <FacebookShareButton {...fbProps}>
      <FacebookIcon size={40} round={true} crossOrigin="true" />
    </FacebookShareButton>
  );
};

export const WhatsappShare = ({ gameUrl }: TProps) => {
  const WhatsappProps = {
    style: {
      padding: "2px",
    },
    title: `I just made my picks on Wager Town, a weekly wagering competition with cash prizes. Can you top my score this week?:`,

    url: gameUrl,
  } as any;
  return (
    <WhatsappShareButton {...WhatsappProps}>
      <WhatsappIcon size={40} round={true} crossOrigin="true" />
    </WhatsappShareButton>
  );
};

export const RedditShare = ({ gameUrl }: TProps) => {
  const RedditProps = {
    style: {
      padding: "2px",
    },
    title: "Wager Town - Place Risk-Free Bets on Your Favorite Teams",
    url: gameUrl,
  } as any;
  return (
    <RedditShareButton {...RedditProps}>
      <RedditIcon size={40} round={true} crossOrigin="true" />
    </RedditShareButton>
  );
};
