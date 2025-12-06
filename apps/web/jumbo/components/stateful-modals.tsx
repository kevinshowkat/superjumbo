import { faCloudDownloadAlt } from "@fortawesome/pro-solid-svg-icons";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import React, { useEffect, useState } from "react";
import Modal, { ModalProps } from "react-bootstrap/Modal";

interface StatefulModalProps extends ModalProps {
  /** Unique ID to ensure consistency. */
  modalId: string;
  /** Whether the modal should live in the session or permanently */
  storageType: "session" | "permanent";

  /** If included will create a link that shows this modal. */
  linkText?: string;

  /** How many times should this be shown by default? */
  maxTimesShown?: number;
}

const StatefulModal: React.FC<StatefulModalProps> = ({
  modalId,
  storageType,
  maxTimesShown = 1,
  linkText,
  children,
  ...rest
}) => {
  const [show, setShow] = useState(false);

  useEffect(() => {
    const storage = storageType === "session" ? sessionStorage : localStorage;
    const value = JSON.parse(storage[`jumbo-modal-${modalId}`] || "0");
    if (value < maxTimesShown) {
      setShow(true);
      storage[`jumbo-modal-${modalId}`] = JSON.stringify(value + 1);
    }
  }, [setShow]);

  return (
    <>
      {linkText ? (
        <a
          href="#"
          onClick={(e) => {
            e.preventDefault();
            setShow(true);
          }}
        >
          <span className="spinner-pink">{linkText}</span>
        </a>
      ) : null}
      <Modal show={show} onHide={() => setShow(false)} {...rest}>
        {children}
      </Modal>
    </>
  );
};

export default StatefulModal;
