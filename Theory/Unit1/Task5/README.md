# Task 5 – LocalStorage, SessionStorage and JSON

## Aim

To understand browser-based data storage using LocalStorage and SessionStorage and perform data conversion using JSON in JavaScript.

## Concepts Covered

- Web Storage API
- LocalStorage
- SessionStorage
- JavaScript objects
- JSON.stringify()
- JSON.parse()
- DOM manipulation
- Data storage, retrieval and deletion

## Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Webpage structure |
| JavaScript | Application logic |
| Web Storage API | Browser-based data storage |
| JSON | Structured data representation |
| Chrome DevTools | Browser storage inspection |

## Project Structure

```text
Task5/
├── Screenshots/
├── index.html
├── script.js
└── README.md
```

## How to Run

No additional package installation is required.

Start a local development server:

```bash
python -m http.server 5500
```

Open http://localhost:5500/index.html in a web browser.

## Working of the Application

### LocalStorage

LocalStorage stores data in the browser without an automatic expiration time. The application demonstrates saving, retrieving and removing data using setItem(), getItem() and removeItem().

### SessionStorage

SessionStorage stores data for the duration of a browser tab's session. The stored data remains available when the page is refreshed.

### JSON

JSON is used to represent structured data. The application converts a JavaScript student object into a JSON string using JSON.stringify() and converts it back into an object using JSON.parse().

## LocalStorage vs SessionStorage

| Feature | LocalStorage | SessionStorage |
|---|---|---|
| Lifetime | Until cleared | Browser tab session |
| Page refresh | Data retained | Data retained |
| Closing the tab | Data retained | Session normally ends |
| Data format | Strings | Strings |

## Output Screenshots

### Application Homepage

![Homepage](Screenshots/home.png)

### LocalStorage

![LocalStorage](Screenshots/local-storage.png)

### SessionStorage

![SessionStorage](Screenshots/session-storage.png)

### JSON Conversion

![JSON Output](Screenshots/json-output.png)

### Browser Storage Inspection

![DevTools](Screenshots/devtools-storage.png)

## Learning Outcome

This task demonstrates how web applications store, retrieve and remove data on the client side. It also explains the conversion of JavaScript objects into JSON strings and vice versa.

## Conclusion

A browser-based application was implemented using HTML and JavaScript to demonstrate LocalStorage, SessionStorage and JSON data handling.