# Full-Stack Todo App

This project is a full-stack Todo application built with Angular (frontend), CherryPy (Python backend), and MongoDB (database).

## Features

- Add, complete, and delete todo tasks
- Tasks are persisted in MongoDB
- Responsive UI with visual feedback for completed tasks
- RESTful backend API with CORS enabled

## Project Structure

- **Frontend:** Angular (`/Frontend/todo-app`)
  - Components, services, and styles for the UI
- **Backend:** CherryPy (`/Backend/app.py`)
  - REST API for CRUD operations, connects to MongoDB
- **Database:** MongoDB (`todo_db.todos`)
  - Stores todo tasks

## Getting Started

### Backend

1. Install dependencies:
   ```bash
   pip install cherrypy pymongo
   ```
2. Start MongoDB server.
3. Run the backend:
   ```bash
   python app.py
   ```

### Frontend

1. Install dependencies:
   ```bash
   npm install
   ```
2. Start the Angular dev server:
   ```bash
   ng serve
   ```
3. Open [http://localhost:4200](http://localhost:4200) in your browser.

## API Endpoints

- `GET /todos` - List all todos
- `POST /todos` - Add a new todo
- `PUT /todos/{id}` - Update a todo (mark as completed)
- `DELETE /todos/{id}` - Delete a todo

## How It Works

- The Angular frontend uses `TodoService` to communicate with the backend.
- The backend exposes REST endpoints and updates MongoDB.
- UI updates reflect changes in the database in real time.

## Contributing

Feel free to fork and submit pull requests!

---

## 3. **Push to GitHub**

1. Initialize git (if not already):
   ```sh
   git init
   ```
2. Add all files:
   ```sh
   git add .
   ```
3. Commit with a message:
   ```sh
   git commit -m "Initial full-stack Todo app with Angular, CherryPy, and MongoDB"
   ```
4. Create a new repo on GitHub and follow the instructions to push.

---

**Tip:**  
Add a `.gitignore` for `node_modules`, `dist`, and any environment files.

---

Let me know if you want exact comment blocks for each file or help with the push commands!# Full-Stack Todo App

This project is a full-stack Todo application built with Angular (frontend), CherryPy (Python backend), and MongoDB (database).

## Features

- Add, complete, and delete todo tasks
- Tasks are persisted in MongoDB
- Responsive UI with visual feedback for completed tasks
- RESTful backend API with CORS enabled

## Project Structure

- **Frontend:** Angular (`/Frontend/todo-app`)
  - Components, services, and styles for the UI
- **Backend:** CherryPy (`/Backend/app.py`)
  - REST API for CRUD operations, connects to MongoDB
- **Database:** MongoDB (`todo_db.todos`)
  - Stores todo tasks

## Getting Started

### Backend

1. Install dependencies:
   ```bash
   pip install cherrypy pymongo
   ```
2. Start MongoDB server.
3. Run the backend:
   ```bash
   python app.py
   ```

### Frontend

1. Install dependencies:
   ```bash
   npm install
   ```
2. Start the Angular dev server:
   ```bash
   ng serve
   ```
3. Open [http://localhost:4200](http://localhost:4200) in your browser.

## API Endpoints

- `GET /todos` - List all todos
- `POST /todos` - Add a new todo
- `PUT /todos/{id}` - Update a todo (mark as completed)
- `DELETE /todos/{id}` - Delete a todo

## How It Works

- The Angular frontend uses `TodoService` to communicate with the backend.
- The backend exposes REST endpoints and updates MongoDB.
- UI updates reflect changes in the database in real time.

## Contributing

Feel free to fork and submit pull requests!

---

## 3. **Push to GitHub**

1. Initialize git (if not already):
   ```sh
   git init
   ```
2. Add all files:
   ```sh
   git add .
   ```
3. Commit with a message:
   ```sh
   git commit -m "Initial full-stack Todo app with Angular, CherryPy, and MongoDB"
   ```
4. Create a new repo on GitHub and follow the instructions to push.

---

**Tip:**  
Add a `.gitignore` for `node_modules`, `dist`, and any environment files.

---

Let me know if you want exact comment blocks for each file or help
