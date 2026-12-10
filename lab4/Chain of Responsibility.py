class Comment:
    def __init__(self, author, text, is_controversial=False):
        self.author = author
        self.text = text
        self.is_controversial = is_controversial


class ModerationHandler:
    def __init__(self):
        self.next_handler = None

    def set_next(self, next_handler):
        self.next_handler = next_handler
        return next_handler

    def handle(self, comment):
        raise NotImplementedError


class SpamFilterHandler(ModerationHandler):
    def handle(self, comment):
        if "http://" in comment.text:
            print(f"{comment.author} обнаружен спам.")
            return

        if self.next_handler:
            self.next_handler.handle(comment)


class ProfanityFilterHandler(ModerationHandler):
    def handle(self, comment):
        if "мат" in comment.text:
            print(f"{comment.author} нецензурная лексика.")
            return

        if self.next_handler:
            self.next_handler.handle(comment)


class HumanModeratorHandler(ModerationHandler):
    def handle(self, comment):
        if comment.is_controversial:
            print(f"{comment.author} спорный контент.")