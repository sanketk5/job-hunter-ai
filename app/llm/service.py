from app.llm.factory import LLMFactory


class LLMService:

    def __init__(self):

        self.provider = LLMFactory.create()

    def generate(self, prompt):

        return self.provider.generate(prompt)
