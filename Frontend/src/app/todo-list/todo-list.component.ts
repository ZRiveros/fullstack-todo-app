
/**
 * TodoListComponent
 * -----------------
 * Displays the todo list UI and handles user interactions.
 * Uses TodoService to communicate with the backend.
 * Features: Add, complete, delete tasks.
 * Last updated: 2025-08-07
 */

import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { TodoService } from '../todo.service';

@Component({
  selector: 'app-todo-list',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './todo-list.component.html',
  styleUrls: ['./todo-list.component.scss']
})
export class TodoListComponent {
  todoList: any[] = [];

  constructor(private todoService: TodoService) {}

  ngOnInit() {
    this.loadTodos();
  }

  loadTodos() {
    this.todoService.getTodos().subscribe(todos => {
      this.todoList = todos;
    });
  }

  addTask(taskInput: HTMLInputElement) {
    const task = taskInput.value.trim();
    if (task) {
      this.todoService.addTodo({ task, completed: false }).subscribe(newTodo => {
        this.todoList.push(newTodo);
        taskInput.value = '';
      });
    }
  }

  toggleCompleted(todo: any) {
    const { _id, ...updateData } = todo;
    updateData.completed = !todo.completed;
    this.todoService.updateTodo(todo._id, updateData)
      .subscribe(() => {
        this.loadTodos();
      });
  }

  deleteTask(id: string) {
    this.todoService.deleteTodo(id).subscribe(() => {
      this.todoList = this.todoList.filter(t => t._id !== id);
    });
  }
}