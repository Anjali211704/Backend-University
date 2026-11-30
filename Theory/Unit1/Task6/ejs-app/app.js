
const express = require("express");
const path = require("path");

const app = express();
const PORT = 3006;

app.set("view engine", "ejs");

app.set("views", path.join(__dirname, "views"));

app.use(express.static(path.join(__dirname, "public")));

const students = [
    { id: 1, name: "Anjali", branch: "CSE", semester: 5 },
    { id: 2, name: "Aarav", branch: "CSE", semester: 5 },
    { id: 3, name: "Diya", branch: "ECE", semester: 5 },
    { id: 4, name: "Rohan", branch: "IT", semester: 5 }
];

// Student list page
app.get("/", (req, res) => {
    res.render("index", {
        title: "Student Management System",
        students: students
    });
});

// About page
app.get("/about", (req, res) => {
    res.render("about", {
        course: "Backend Development",
        lecturer: "Prateek Raj Gautam"
    });
});

app.listen(PORT, () => {
    console.log(`EJS server running at http://localhost:${PORT}`);
});
