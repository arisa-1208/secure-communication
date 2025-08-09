# data_structures.py
# Defines the basic Person and Message classes for the project.

class Person:
    def __init__(self, user_id):
        self.id = user_id
        self.public_key = None
        self.private_key = None
        self.inbox = []  # stores Message objects they receive

class Message:
    def __init__(self, sender_id, receiver_id, metadata, body):
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.metadata = metadata  # dictionary with extra info (e.g., type, signature)
        self.body = body          # the main message content (string)
