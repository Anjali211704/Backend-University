# Task 4 – Sessions, Cookies and State Management

## Aim

To understand and implement state management in backend applications using sessions, cookies and query strings with Node.js and Express.js.

## Concepts Covered

- HTTP statelessness
- Session management
- Cookie creation, retrieval and deletion
- Session-based login and logout
- Query parameters
- Session-based visitor counter
- Cookie security attributes

## Technologies and Packages Used

| Technology | Purpose |
|---|---|
| Node.js | JavaScript runtime environment |
| Express.js | Backend framework and routing |
| express-session | Server-side session management |
| cookie-parser | Reading browser cookies |
| JavaScript | Application logic |

## Project Structure

```text
Task4/
├── Screenshots/
├── app.js
├── package.json
├── package-lock.json
└── README.md
```

## Installation and Setup

Install the required dependencies:

```bash
npm install
```

Start the application:

```bash
node app.js
```

Server URL: http://localhost:3004

## Route Explanation

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Displays the application homepage |
| GET | /login | Creates a user session for demonstration |
| GET | /profile | Displays the session user's information |
| GET | /logout | Destroys the existing session |
| GET | /set-cookie | Creates a browser cookie |
| GET | /get-cookie | Retrieves the stored cookie |
| GET | /delete-cookie | Removes the browser cookie |
| GET | /session | Maintains a visitor counter |
| GET | /query | Processes URL query parameters |

## Working of the Application

### Session Management

Sessions maintain user information on the server across multiple HTTP requests. The login route creates a demonstration session, the profile route retrieves the stored user information, and the logout route destroys the session.

### Cookie Management

Cookies store small amounts of information in the browser. The application demonstrates how cookies can be created, retrieved and deleted using Express.js.

### Query Strings

Query strings allow information to be passed through URL parameters. The application retrieves the user's name and role using `req.query`.

### Visitor Counter

The session-based visitor counter maintains the number of visits made by a user. The counter increases whenever the page is refreshed.

### Cookie Security

The application demonstrates cookie attributes such as `httpOnly`, `sameSite` and `maxAge`. The secure attribute is disabled for local HTTP development.

## Output Screenshots

### Homepage

![Homepage](Screenshots/home.png)

### Session Profile

![Session Profile](Screenshots/session-profile.png)

### Session Logout

![Session Logout](Screenshots/session-logout.png)

### Cookie Retrieval

![Cookie Retrieval](Screenshots/cookie.png)

### Cookie Deletion

![Cookie Deletion](Screenshots/delete-cookie.png)

### Session Counter

![Session Counter](Screenshots/session-counter.png)

### Query String

![Query String](Screenshots/query-string.png)

## Learning Outcome

This task demonstrates how backend applications maintain state across multiple HTTP requests using sessions, cookies and query parameters.

## Conclusion

An Express.js application was developed to demonstrate session management, cookie handling and state management in backend development.