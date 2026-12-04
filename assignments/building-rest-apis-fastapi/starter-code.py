# Starter Code for Building REST APIs with FastAPI

from fastapi import FastAPI

app = FastAPI()

tasks = []
next_task_id = 1


# TODO: Create a Pydantic model named TaskCreate.


@app.get("/")
def read_root():
    # TODO: Return a welcome message.
    pass


# TODO: Add POST /tasks.

# TODO: Add GET /tasks and GET /tasks/{task_id}.

# TODO: Add PUT /tasks/{task_id} and DELETE /tasks/{task_id}.
