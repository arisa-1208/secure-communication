# signing.py
# Core logic for creating and verifying digital signatures.

import rsa # type: ignore
from data_structures import Message

def attach_keys(person, key_size=2048):
    """Generate and attach a public/private RSA keypair to a Person."""
    pub, priv = rsa.newkeys(key_size)
    person.public_key = pub
    person.private_key = priv

def send_signed_message(sender, receiver, plaintext):
    """
    Sign a message with the sender's private key and deliver it to the receiver's inbox.
    """
    if not sender.private_key:
        raise ValueError("Sender needs a private key to sign.")

    # Create signature for the plaintext
    signature = rsa.sign(plaintext.encode('utf8'), sender.private_key, 'SHA-256')

    # Include signature in metadata
    metadata = {
        "type": "signed",
        "sender_id": sender.id,
        "signature": signature
    }

    msg = Message(sender.id, receiver.id, metadata, plaintext)
    receiver.inbox.append(msg)
    return msg

def verify_signed_message(sender, message_obj):
    """
    Verify the message's signature using the sender's public key.
    Returns True if valid, False otherwise.
    """
    signature = message_obj.metadata.get("signature")
    if not signature:
        return False

    try:
        rsa.verify(message_obj.body.encode('utf8'), signature, sender.public_key)
        return True
    except rsa.VerificationError:
        return False