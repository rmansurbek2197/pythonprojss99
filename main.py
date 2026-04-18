class Workflow:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def execute_tasks(self):
        for task in self.tasks:
            task.execute()

class Task:
    def __init__(self, name):
        self.name = name

    def execute(self):
        print(f"Executing task {self.name}")

class SendEmailTask(Task):
    def __init__(self, recipient, message):
        super().__init__("Send Email")
        self.recipient = recipient
        self.message = message

    def execute(self):
        print(f"Sending email to {self.recipient} with message {self.message}")

class CreateFileTask(Task):
    def __init__(self, filename):
        super().__init__("Create File")
        self.filename = filename

    def execute(self):
        with open(self.filename, "w") as f:
            f.write("")

workflow = Workflow()
workflow.add_task(SendEmailTask("user@example.com", "Hello, world!"))
workflow.add_task(CreateFileTask("example.txt"))
workflow.execute_tasks()