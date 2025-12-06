import React from "react";
import Container from "react-bootstrap/Container";
import { Link } from "react-router-dom";
const Footer: React.FC = () => {
  return (
    <footer className="bg-secondary jumbo-footer">
      <Container className="text-center">
        <span className="p-2">
          <Link to="/rules">Rules</Link>
        </span>
        <span className="p-2">
          <Link to="/tos">Terms</Link>
        </span>
        <span className="p-2">
          <Link to="/privacy">Privacy</Link>
        </span>
        <span className="p-2">
          <a href="/about">About</a>
        </span>
      </Container>
    </footer>
  );
};
export default Footer;
