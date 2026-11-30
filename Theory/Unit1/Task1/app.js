
const express = require("express");
const app = express();

const PORT = 3002;

app.set("view engine", "ejs");

// Sample student data
const students = [
    { id: 1, name: "Aarav", branch: "CSE" },
    { id: 2, name: "Diya", branch: "ECE" },
    { id: 3, name: "Rohan", branch: "IT" },
    { id: 4, name: "Anjali", branch: "CSE" }
];

// Hello World route
app.get("/", (req, res) => {
    res.send("Hello from Node.js and Express!");
});

// About route
app.get("/about", (req, res) => {
    res.send("This is the About page.");
});

// Return all students in JSON
app.get("/students", (req, res) => {
    res.json(students);
});

// Filter students by branch
app.get("/students/branch/:branch", (req, res) => {
    const branch = req.params.branch.toUpperCase();

    const result = students.filter(
        student => student.branch === branch
    );

    res.json(result);
});

// Find a student by ID
app.get("/students/:id", (req, res) => {
    const student = students.find(
        s => s.id === Number(req.params.id)
    );

    if (student) {
        res.json(student);
    } else {
        res.status(404).json({
            error: "Student not found"
        });
    }
});

// Send HTML response
app.get("/html", (req, res) => {
    res.send(`
        <h1>Student Management API</h1>
        <p>Welcome to the backend server.</p>
        <a href="/students">View Students JSON</a>
        <br>
        <a href="/student-list">View Students Page</a>
    `);
});

// Render student list using EJS
app.get("/student-list", (req, res) => {
    res.render("students", { students });
});

// Start server
app.listen(PORT, () => {
    console.log(`Server running at http://localhost:${PORT}`);
});
