# --- User Class ---
# Represents an individual user in the communication graph.
# Each user has a unique ID and may have associated metadata.
class User:
    def __init__(self, user_id):
        self.id = user_id
        self.metadata = {}

    def get_id(self):
        return self.id

    def set_metadata(self, key, value):
        self.metadata[key] = value

    def get_metadata(self, key):
        # Returns the value for a metadata key, or None if not found.
        return self.metadata.get(key)

# --- Message Class ---
# Represents a message sent between two users.
# Includes sender ID, receiver ID, metadata (e.g., compression method), and the message body.
class Message:
    def __init__(self, sender, receiver, metadata, body):
        self.sender = sender
        self.receiver = receiver
        self.metadata = metadata
        self.body = body

    def get_sender(self):
        return self.sender

    def get_receiver(self):
        return self.receiver

    def get_metadata(self):
        return self.metadata

    def get_body(self):
        return self.body

    def __str__(self):
        # Provides a formatted string representation of the message.
        return f"From: {self.sender}\nTo: {self.receiver}\nMetadata: {self.metadata}\nMessage: {self.body}"

# --- CommunicationGraph Class ---
# Represents the network (graph) of users.
# Users (nodes) are stored in a dictionary and messages can be sent between any two nodes.
class CommunicationGraph:
    def __init__(self):
        self.nodes = {}

    # Adds a user (node) to the graph if they are not already present.
    def add_node(self, user_id):
        if user_id not in self.nodes:
            node = User(user_id)
            self.nodes[user_id] = node
            return node
        return self.nodes[user_id]

    def get_node(self, user_id):
        return self.nodes.get(user_id)

    # Simulates sending a message between users in the graph.
    def send_message(self, message):
        sender = self.nodes.get(message.get_sender())
        receiver = self.nodes.get(message.get_receiver())

        if not sender or not receiver:
            print("Error: Sender or receiver was not found.")
            return

        print("Message has been sent!\n" + str(message))

# --- RLECompressor Class ---
# Provides run-length encoding and decoding methods for message compression.
class RLECompressor:
    @staticmethod
    def run_length_encode(input_str):
        # Compresses a string using run-length encoding.
        if not input_str:
            return ""
        
        encoded = []
        count = 1
        for i in range(1, len(input_str)):
            if input_str[i] == input_str[i-1]:
                count += 1
            else:
                encoded.append(f"{input_str[i-1]}{count}")
                count = 1
        encoded.append(f"{input_str[-1]}{count}")
        return "".join(encoded)

    @staticmethod
    def run_length_decode(encoded_str):
        # Decodes a run-length encoded string.
        decoded = []
        i = 0
        while i < len(encoded_str):
            char = encoded_str[i]
            i += 1
            count_str = ""
            while i < len(encoded_str) and encoded_str[i].isdigit():
                count_str += encoded_str[i]
                i += 1
            count = int(count_str)
            decoded.append(char * count)
        return "".join(decoded)

# --- Main execution block ---
# The main method to demonstrate the functionality of the classes.
if __name__ == "__main__":
    graph = CommunicationGraph()

    # Add users (nodes) to the communication graph
    john = graph.add_node("John")
    jane = graph.add_node("Jane")

    # Assign metadata to each user (e.g., email)
    john.set_metadata("email", "john@example.com")
    jane.set_metadata("email", "jane@example.com")

    # Example message 1: Compress, send, and decode a message
    message_body = "AAABBBBCDDDDD"
    compressed_body = RLECompressor.run_length_encode(message_body)

    message = Message("John", "Jane", "Run-Length Encoded", compressed_body)
    graph.send_message(message)
    print("Decoded:", RLECompressor.run_length_decode(compressed_body), "\n")

    # Example message 2: Compress, send, and decode another message
    message_body2 = "ppppqqrrrrsstt"
    compressed_body2 = RLECompressor.run_length_encode(message_body2)

    message2 = Message("Jane", "John", "Run-Length Encoded", compressed_body2)
    graph.send_message(message2)
    print("Decoded:", RLECompressor.run_length_decode(compressed_body2))