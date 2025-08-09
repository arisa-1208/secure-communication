# main_signed_demo.py
# Simple test script to demonstrate Problem 4 functionality,
# including a demonstration of message tampering.

from data_structures import Person, Message
from signing import attach_keys, send_signed_message, verify_signed_message

def run_demo():
    print("--- Running Signed Message Demo ---")

    # 1) Setup: make two people and give them keys
    alice = Person("alice")
    bob = Person("bob")
    attach_keys(alice)
    attach_keys(bob)
    print("Keys generated for Alice and Bob.")

    # 2) Alice sends Bob a signed message
    plaintext = "Meet at 4pm in the library."
    print(f"\nAlice is sending a signed message to Bob: '{plaintext}'")
    msg = send_signed_message(alice, bob, plaintext)

    # 3) Bob verifies the message using Alice's public key
    print("\nBob is verifying the message (original):")
    is_valid = verify_signed_message(alice, msg)
    print("  Message text:", msg.body)
    print("  Signed by:", msg.metadata["sender_id"])
    print("  Signature valid?", is_valid)

    print("\n" + "-"*50 + "\n")

    # 4) Tampering demo: attacker changes the message text
    # make a separate Message so the original isn't destroyed
    msg_tampered = Message(
        sender_id=msg.sender_id,
        receiver_id=msg.receiver_id,
        metadata=msg.metadata,  # keep the same signature/metadata
        body="Meet at 5pm in the cafe instead."  # attacker changes the body
    )
    print("--- Demonstration of a tampered message ---")
    print(f"Tampered message text: '{msg_tampered.body}'")

    print("Bob tries to verify the tampered message...")
    is_valid_tampered = verify_signed_message(alice, msg_tampered)
    print("  Signature valid after tampering?", is_valid_tampered)

if __name__ == "__main__":
    run_demo()
