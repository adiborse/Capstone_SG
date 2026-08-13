import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { BookService } from '../../services/book.service';

@Component({
  selector: 'app-books',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './books.html',
  styleUrls: ['./books.css']
})
export class Books implements OnInit {

  books: any[] = [];

  book = {
    title: '',
    author: '',
    isbn: '',
    category: '',
    publication_year: 2025,
    quantity: 0,
    available_quantity: 0
  };

  constructor(private bookService: BookService) {}

  ngOnInit() {
    this.loadBooks();
  }

  loadBooks() {
    this.bookService.getBooks().subscribe((data: any) => {
      this.books = data;
    });
  }

  addBook() {

    this.book.available_quantity =
      this.book.quantity;

    this.bookService.addBook(this.book)
      .subscribe(() => {

        this.loadBooks();

        this.book = {
          title: '',
          author: '',
          isbn: '',
          category: '',
          publication_year: 2025,
          quantity: 0,
          available_quantity: 0
        };

      });
  }

  deleteBook(id: number) {

    this.bookService
      .deleteBook(id)
      .subscribe(() => this.loadBooks());
  }
}