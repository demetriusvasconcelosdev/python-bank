def signed_amount(cents, action):
    if (
        type(cents) != int
        or not 0 < cents <= 100000000
        or action not in ("withdraw", "deposit")
    ):
        raise ValueError("Invalid transfer")
    return -cents if action == "withdraw" else cents
