"""
Conversation memory for the AI assistant.
"""


class ConversationMemory:

    def __init__(self):

        self.history = []

    def add(self, role, content):

        self.history.append(
            {
                "role": role,
                "content": content
            }
        )

    def get_messages(self):

        return self.history[-10:]

    def clear(self):

        self.history.clear()