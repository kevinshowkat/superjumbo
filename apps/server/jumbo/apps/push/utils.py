from webpush import send_user_notification


def send_notification(user, title, message, url=None):
    """Wrapper to handle user notification."""
    payload = {"head": f"{title}", "body": message}
    if url is not None:
        payload["url"] = url
    send_user_notification(user=user, payload=payload, ttl=0)
