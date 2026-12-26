"""Generate a Daraja M-Pesa SecurityCredential locally.

The initiator password is read with terminal echo disabled and is never written
to disk or printed. The script prints only the RSA-encrypted, base64 credential.
Use Safaricom's certificate for the same environment (Production here).
"""

from __future__ import annotations

import argparse
import base64
import getpass
import sys
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def load_public_key(certificate_path: Path) -> rsa.RSAPublicKey:
    """Load an RSA public key from a PEM/DER X.509 certificate or PEM key."""
    try:
        raw = certificate_path.read_bytes()
    except OSError as exc:
        raise ValueError(f"Cannot read certificate file: {exc}") from exc

    public_key = None
    for loader in (x509.load_pem_x509_certificate, x509.load_der_x509_certificate):
        try:
            public_key = loader(raw).public_key()
            break
        except ValueError:
            continue

    if public_key is None:
        try:
            public_key = serialization.load_pem_public_key(raw)
        except ValueError as exc:
            raise ValueError(
                "Unsupported certificate format. Download Safaricom's Production "
                "public certificate from Daraja Docs."
            ) from exc

    if not isinstance(public_key, rsa.RSAPublicKey):
        raise ValueError("Safaricom's certificate must contain an RSA public key.")
    return public_key


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Encrypt an M-Pesa API initiator password with Safaricom's public certificate."
    )
    parser.add_argument(
        "certificate",
        nargs="?",
        help="Safaricom Production certificate (.cer/.pem). If omitted, you will be prompted.",
    )
    args = parser.parse_args()

    certificate_name = args.certificate or input(
        "Path to Safaricom Production certificate: "
    ).strip().strip('"')
    certificate_path = Path(certificate_name).expanduser()
    if not certificate_path.is_file():
        print("Certificate file not found. Nothing was generated.", file=sys.stderr)
        return 2

    try:
        public_key = load_public_key(certificate_path)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    password = getpass.getpass("kuccps API operator password (input hidden): ")
    if not password:
        print("Password was empty. Nothing was generated.", file=sys.stderr)
        return 2

    try:
        encrypted = public_key.encrypt(password.encode("utf-8"), padding.PKCS1v15())
    except ValueError as exc:
        print(f"Could not encrypt the password with this certificate: {exc}", file=sys.stderr)
        return 2
    finally:
        # Best effort only: Python strings are immutable and may have other copies.
        password = ""

    print("\nSecurityCredential (copy this value into Render; do not commit it):")
    print(base64.b64encode(encrypted).decode("ascii"))
    print("\nThe plain password was not printed or saved by this script.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
