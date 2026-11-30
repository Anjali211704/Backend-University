# Task 6 – Server-Side Rendering Using EJS and Jinja2

## Aim

To implement server-side rendering using EJS with Express.js and Jinja2 with FastAPI, along with dynamic content generation, CSS styling and static file handling.

## Concepts Covered

- Server-Side Rendering (SSR)
- Template engines
- Dynamic HTML generation
- Passing backend data to templates
- Conditional styling
- External CSS
- Static file handling
- Dynamic date and time rendering

## Technologies Used

| Technology | Purpose |
|---|---|
| Node.js | JavaScript runtime environment |
| Express.js | Backend framework |
| EJS | JavaScript-based template engine |
| Python | Backend programming |
| FastAPI | Python backend framework |
| Jinja2 | Python-based template engine |
| Uvicorn | ASGI server |
| HTML and CSS | Page structure and styling |

## Project Structure

```text
Task6/
├── ejs-app/
│   ├── public/
│   │   └── style.css
│   ├── views/
│   │   ├── index.ejs
│   │   └── about.ejs
│   ├── app.js
│   ├── package.json
│   └── package-lock.json
├── jinja-app/
│   ├── static/
│   │   └── images/
│   │       └── logo.svg
│   ├── templates/
│   │   └── index.html
│   ├── app.py
│   └── requirements.txt
├── Screenshots/
└── README.md
```

## Part A – Express.js and EJS

### Installation and Execution

Navigate to the EJS application:

```bash
cd ejs-app
npm install
node app.js
```

Server URL: http://localhost:3006

### Route Explanation

| Endpoint | Description |
|---|---|
| / | Displays student records in a dynamically rendered table |
| /about | Displays course and lecturer information |
| /style.css | Serves the external CSS stylesheet |

### Working

The Express server passes student records to the EJS template. The template uses a loop to generate table rows dynamically. Conditional styling is applied to display alternating row colors.

An additional route renders course information using the about template. External CSS is served through the public directory.

## Part B – FastAPI and Jinja2

### Installation and Execution

Navigate to the Jinja2 application from the Task6 directory:

```bash
cd jinja-app
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload --port 8006
```

Server URL: http://127.0.0.1:8006

### Route Explanation

| Endpoint | Description |
|---|---|
| / | Renders student information and current date and time |
| /static/images/logo.svg | Serves a static SVG image |

### Working

FastAPI passes student information and the current date and time to the Jinja2 template. The template generates dynamic HTML on the server before sending it to the browser.

StaticFiles is used to serve the image stored inside the static directory. Refreshing the webpage displays the updated server date and time.

## Output Screenshots

### EJS Student Table

![Student Table](Screenshots/ejs-student-table.png)

### EJS About Page

![About Page](Screenshots/ejs-about.png)

### FastAPI and Jinja2 Output

![Jinja2 Output](Screenshots/jinja-output.png)

### Static Image Rendering

![Static Image](Screenshots/static-image.png)

## Learning Outcome

This task demonstrates how template engines generate dynamic HTML on the server, how backend data is passed to templates, and how external stylesheets and static images are served.

## Conclusion

Server-side rendering was implemented using Express.js with EJS and FastAPI with Jinja2 to demonstrate dynamic webpage generation, template rendering and static resource management.