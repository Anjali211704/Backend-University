# Task 1 – Backend Development Using Node.js and Express.js

## Aim

To create a backend server using Node.js and Express.js and understand routing, JSON responses, HTML responses, EJS templating and the HTTP request–response cycle.

## Concepts Covered

- Backend server development
- Client–server communication
- HTTP GET requests
- Express.js routing
- Route parameters
- JSON responses
- HTML responses
- Server-side rendering using EJS
- Data filtering
- HTTP status codes
- Browser Developer Tools

## Technologies Used

| Technology | Purpose |
|---|---|
| Node.js | JavaScript runtime environment |
| Express.js | Backend framework and routing |
| EJS | Dynamic HTML template rendering |
| JavaScript | Application logic and data handling |
| Chrome DevTools | HTTP request and response inspection |

## Project Structure

```
Task1/
├── Screenshots/
│   └── devtools-network.png
├── views/
│   └── students.ejs
├── app.js
├── package.json
├── package-lock.json
└── README.md
```

## Installation and Setup

Install the required dependencies:

```
npm install express ejs
```

Start the backend server:

```
node app.js
```

The server runs at:

```
http://localhost:3002
```

## Route Explanation

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Displays a welcome message |
| GET | /about | Displays information about the application |
| GET | /students | Returns all student records in JSON format |
| GET | /students/:id | Retrieves a student using their ID |
| GET | /students/branch/:branch | Filters students by branch |
| GET | /html | Returns an HTML response |
| GET | /student-list | Renders student details using EJS |

## Working of the Application

The Express server listens for incoming HTTP requests on port 3002. When a client requests a particular URL, Express executes the corresponding route handler and returns the appropriate response.

Student records are stored in a JavaScript array. The application uses the `filter()` method to retrieve students belonging to a particular branch and the `find()` method to search for a student by ID.

If the requested student does not exist, the server returns a 404 status code with an error message.

The EJS template receives student data from the backend and dynamically generates an HTML page.

## HTTP Request–Response Inspection

Chrome Developer Tools can be used to inspect communication between the browser and the Express server.

The Network tab displays information such as:

- Request URL
- HTTP request method
- Response status code
- Request and response headers
- Response content

For a successful GET request to `/students`, the expected status code is `200 OK`.

## Output Screenshot

![HTTP Request and Response](Screenshots/devtools-network.png)

## Expected Output

- Successful execution of the Express server.
- JSON response containing student records.
- Student filtering based on branch.
- Individual student retrieval using route parameters.
- Dynamic HTML rendering through EJS.
- Appropriate error response for an invalid student ID.

## Learning Outcome

This task helped in understanding how backend servers receive requests, process data and generate different types of responses. It also demonstrated dynamic routing, server-side rendering and HTTP communication using Express.js.

## Conclusion

A backend application was developed using Node.js, Express.js and EJS to demonstrate fundamental backend development concepts, routing, data handling and client–server communication.