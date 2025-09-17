# API Design Basics: REST APIs and HTTP Methods

## What is an API?
- **API = Application Programming Interface** (you got it!)
- A way for different software applications to communicate with each other
- Like a waiter in a restaurant - takes your order (request) and brings back food (response)
- Defines how to ask for data and what format you'll get back

## What is REST?
- **REST = Representational State Transfer**
- A set of rules/conventions for designing APIs
- Uses standard HTTP methods to perform operations
- Treats everything as "resources" that can be accessed via URLs

## HTTP Methods (CRUD Operations)

### GET - Retrieve Data
```
GET /users          # Get all users
GET /users/123      # Get user with ID 123
GET /posts?author=john  # Get posts by author john
```
- Like asking "Can I see the menu?" or "What users do you have?"
- Should not change any data
- Safe to call multiple times

### POST - Create New Data
```
POST /users         # Create a new user
POST /posts         # Create a new post
```
- Like saying "Add this new item to your system"
- Sends data in the request body
- Creates something new each time

### PUT - Update/Replace Data
```
PUT /users/123      # Update user 123 completely
PUT /posts/456      # Replace post 456 entirely
```
- Like saying "Replace this entire record with new data"
- Usually replaces the whole resource

### DELETE - Remove Data
```
DELETE /users/123   # Delete user 123
DELETE /posts/456   # Delete post 456
```
- Like saying "Remove this item completely"
- Should be idempotent (safe to call multiple times)

## Real-World Example: Blog API

### Blog Posts Resource
```
GET    /posts           # List all blog posts
GET    /posts/123       # Get specific post
POST   /posts           # Create new post
PUT    /posts/123       # Update entire post
DELETE /posts/123       # Delete post

GET    /posts/123/comments  # Get comments for post 123
POST   /posts/123/comments  # Add comment to post 123
```

### Example Request/Response
```
# Request
GET /posts/123

# Response
{
  "id": 123,
  "title": "Learning APIs",
  "content": "APIs are great for...",
  "author": "Alice",
  "created_at": "2024-01-15T10:30:00Z"
}
```

## Python Example: Using an API
```python
import requests

# GET - Retrieve data
response = requests.get('https://api.example.com/users')
users = response.json()
print(users)

# POST - Create new data
new_user = {
    "name": "Alice",
    "email": "alice@example.com"
}
response = requests.post('https://api.example.com/users', json=new_user)
created_user = response.json()

# PUT - Update data
updated_user = {
    "name": "Alice Smith",
    "email": "alice.smith@example.com"
}
response = requests.put('https://api.example.com/users/123', json=updated_user)

# DELETE - Remove data
response = requests.delete('https://api.example.com/users/123')
```

## Status Codes (What the API tells you back)
- **200 OK** - Success
- **201 Created** - Successfully created new resource
- **400 Bad Request** - Your request was invalid
- **404 Not Found** - Resource doesn't exist
- **500 Internal Server Error** - Something went wrong on server

## API Design Best Practices

### Good URL Design
```
✅ Good:
GET /users/123/posts        # Get posts by user 123
POST /users                 # Create user
PUT /posts/456              # Update post 456

❌ Bad:
GET /getUserPosts?id=123    # Not RESTful
POST /createUser            # Verb in URL
PUT /updatePost456          # ID in path incorrectly
```

### Use Nouns, Not Verbs
- URLs should represent resources (things), not actions
- The HTTP method tells you the action

### Be Consistent
```python
# Consistent naming
/users          # Collection
/users/123      # Specific item
/posts          # Collection  
/posts/456      # Specific item
```

## Why APIs Matter
- **Separation**: Frontend and backend can be developed separately
- **Reusability**: Same API can serve web app, mobile app, etc.
- **Integration**: Different systems can work together
- **Scalability**: Can distribute load across multiple servers

## Connecting to Your Python Knowledge
Remember your Python functions? APIs are like functions for the web:

```python
# Python function
def get_user(user_id):
    return user_data

# API equivalent
GET /users/123
```

Both take input, process it, and return output - APIs just do it over the internet!

## Your Understanding
You correctly identified that API stands for "Application Programming Interface" - that's the foundation! APIs are essentially contracts that define how different pieces of software can talk to each other, and REST APIs use HTTP methods to make this communication standardized and predictable.