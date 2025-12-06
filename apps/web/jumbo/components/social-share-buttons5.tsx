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
  game: Game;
  gameUrl: string;
  multiplier?: number;
  prop?: string;
}

export const TwitterShare = ({ prop, gameUrl, multiplier }: TProps) => {
  const twitterProps = {
    style: {
      padding: "2px",
    },
    title: `Answer this question correctly to win $${(multiplier || 0).toFixed(
      2
    )}: ${prop}`,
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

export const FacebookShare = ({ prop, gameUrl, multiplier }: TProps) => {
  const fbProps = {
    quote: `Answer this question correctly to win $${(multiplier || 0).toFixed(
      2
    )}: ${prop}`,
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

export const WhatsappShare = ({ prop, gameUrl, multiplier }: TProps) => {
  const WhatsappProps = {
    style: {
      padding: "2px",
    },
    title: `Answer this question correctly to win $${(multiplier || 0).toFixed(
      2
    )}: ${prop}`,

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
