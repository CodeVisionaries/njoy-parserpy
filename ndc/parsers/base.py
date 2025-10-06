class BaseParser:
    def __init__(self, callback=None):
        self.data = {}
        self.callback = callback

    def parse(self, content: str):
        if self.callback:
            self.callback(content)

        return {"content": content}
