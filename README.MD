# Project Name

Tetris Games Store

## Overview

This repository has the full application for tetris games store, which a game selling application.

## Technologies Used
- python
- django
- postgres DB
- HTML
- CSS

## Features

- User registration
- User login and logout
- Authentication middleware
- Product Management (crud)
- Category Management (crud)
- Order Management (crud)
- cart Management


## Getting Started

### Prerequisites

Install:

- python
- postgres

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/nasserebrahim321-cyber/Unit4_TetrisGames_Ordering_System.git
cd Unit4_TetrisGames_Ordering_System
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the environment file

Create `.env` in the root directory:

```env
DB_NAME=product_db
DB_PASSWORD=123
```


### 4. Start the development server

```bash
python manage.py runserver
```


## Database Models

### User

| Field       | Type   | Rules                       |
| ----------- | ------ | --------------------------- |
| `username`  | String | Required, unique, trimmed   |
| `email`     | String | Required, unique, lowercase |
| `password`  | String | Required, hashed            |
| `role`      | String | `CUSTOMER`,`ADMIN` OR `STAFF`|
| `created_at` | Date   | Generated automatically     |
| `updated_at` | Date   | Generated automatically     |

### Category

### Product

### Order

### Order_Product

### Payment


## User Stories
1- the customer can register / login to the website
2- the customer can view all game products
3- the customer can purchase the physical game 
4- the customer can track his/her purchase
5- the customer can pay for his/her order
6- the customer can manage his/her profile
7- the customer can cancel his/her order
8- the customer can issue a refund case
9- the staff can manage the games in the website (full crud : create, edit, view and delete)
10- the staff can track the customers order
11- the staff can either reject / accept refund
12- the staff can manage his/her profile
13- the admin can manage all user's profiles (full crud : create, edit, view, delete)
14- the admin can view statistics of overall site performance
15- the admin can manage roles of the users


## Entity Relationships

![alt text](tetris_games_erd.png)