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
mk;ldsm




## Installation

### 1. Clone the repository

```bash
git clone BACKEND_REPOSITORY_URL
cd BACKEND_REPOSITORY_NAME
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the environment file

Create `.env` in the root directory:

```env
DB_NAME=your-database-name
DB_PASSWORD=your-database-password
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

One table for each model


## User Stories



## Entity Relationships

Add your ERD image here: