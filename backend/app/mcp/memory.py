class ExecutionMemory:
    def __init__(self):
        self.steps = []

    def add(self, step: str, result: str):
        self.steps.append({
            "step": step,
            "result": result
        })

    def summary(self) -> str:
        text = []
        for i, item in enumerate(self.steps, start=1):
            text.append(f"Step {i}: {item['step']}\nResult: {item['result']}")
        return "\n\n".join(text)
