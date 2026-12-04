# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI that uses HTTP methods, path and query parameters, Pydantic models, and JSON responses to manage a collection of tasks.

## 📝 Tasks

### 🛠️ Create the FastAPI Application

#### Description
Open `starter-code.py` and create a FastAPI application with an in-memory task collection.

#### Requirements
Completed program should:

- Import `FastAPI` and create an application named `app`
- Store tasks in an in-memory list
- Provide a `GET /` route that returns a welcome message in JSON format
- Run the app locally with `uvicorn starter-code:app --reload`

### 🛠️ Add Tasks with a Pydantic Model

#### Description
Define a Pydantic model for incoming task data and add a route that creates a task.

#### Requirements
Completed program should:

- Create a `TaskCreate` model with a required `title` string and an optional `completed` boolean that defaults to `False`
- Add a `POST /tasks` route that accepts a `TaskCreate` request body
- Assign each new task a unique integer `id`
- Add the task to the in-memory list
- Return the created task with HTTP status code `201`

### 🛠️ Read and Filter Tasks

#### Description
Add routes that retrieve individual tasks and filter the task collection.

#### Requirements
Completed program should:

- Add a `GET /tasks` route that accepts an optional `completed` query parameter
- Return every task when `completed` is omitted
- Filter tasks when `completed=true` or `completed=false` is supplied
- Add a `GET /tasks/{task_id}` route that returns the matching task
- Return HTTP status code `404` with a clear detail message when a task ID is not found

### 🛠️ Update and Delete Tasks

#### Description
Complete the API by allowing students to update and remove tasks.

#### Requirements
Completed program should:

- Add a `PUT /tasks/{task_id}` route that accepts a `TaskCreate` request body
- Replace the matching task's title and completed status
- Return `404` when the task ID is not found
- Add a `DELETE /tasks/{task_id}` route that removes the matching task
- Return `404` when the task ID is not found
- Return a JSON confirmation message when deletion succeeds
