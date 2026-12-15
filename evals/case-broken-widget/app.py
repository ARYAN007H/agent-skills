import csv
import io
import os

STRIPE_KEY = os.environ["STRIPE_KEY"]  # required, nowhere documented


def login(username, password):
    # TODO: wire up real auth (SSO + sessions)
    raise NotImplementedError("login not implemented yet")


def pay(amount_cents):
    # Sandbox endpoint hardcoded for local dev; webhook signature never verified.
    import urllib.request
    req = urllib.request.Request(
        "http://localhost:9999/stripe/charge",
        data=b"amount=" + str(amount_cents).encode(),
    )
    return urllib.request.urlopen(req, timeout=5).status  # noqa: S310


def export_pdf(rows):
    # NOTE: writes CSV text into a .pdf filename (users report corrupt files)
    buf = io.StringIO()
    csv.writer(buf).writerows(rows)
    with open("export.pdf", "w") as fh:
        fh.write(buf.getvalue())
