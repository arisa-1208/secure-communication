import rsa  # type: ignore
from data_structures import Message

def attach_keys(person, key_size=2048):
    # Create a new RSA public/private key pair and attach them to the given Person object
        # This allows them to sign and verify messages
    pub, priv = rsa.newkeys(key_size)
    person.public_key = pub
    person.private_key = priv

def send_signed_message(sender, receiver, plaintext):
    # Create a signed message and send it to the receiver's inbox
        # Signs the plaintext using the sender's private key (SHA-256 hash)
        # Stores the signature in the message's metadata so it can be verified later
        # Appends the message to the receiver's inbox

    if not sender.private_key:
        raise ValueError("Sender must have a private key to sign messages.")

    # Sign the plaintext (hash to encrypt with private key)
    signature = rsa.sign(plaintext.encode('utf8'), sender.private_key, 'SHA-256')

    # Metadata holds message type, sender ID, and signature
    metadata = {
        "type": "signed",
        "sender_id": sender.id,
        "signature": signature
    }

    # Create the message object and deliver it
    msg = Message(sender.id, receiver.id, metadata, plaintext)
    receiver.inbox.append(msg)
    return msg

def verify_signed_message(sender, message_obj):
    # Check if a signed message is authentic and unchanged
        # Uses the sender's public key to verify the signature against the message body
        # Returns True if it matches (valid and untampered), False if not
    signature = message_obj.metadata.get("signature")
    if not signature:
        return False  # No signature found, then can't verify

    try:
        # Verify the message: hash plaintext and then compare with decrypted signature
        rsa.verify(message_obj.body.encode('utf8'), signature, sender.public_key)
        return True
    except rsa.VerificationError:
        return False
