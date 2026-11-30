
const express = require("express");
const session = require("express-session");
const cookieParser = require("cookie-parser");

const app = express();
const PORT = 3004;

app.use(cookieParser());

app.use(session({
    secret: "backend-university-secret",
    resave: false,
    saveUninitialized: false,
    cookie: {
        maxAge: 3600000,
        httpOnly: true,
        secure: false,
        sameSite: "lax"
    }
}));

// Home page
app.get("/", (req, res) => {
    res.send(`
        <h1>Task 4 - State Management</h1>

        <h2>Session Management</h2>
        <p><a href="/login">Login</a></p>
        <p><a href="/profile">View Profile</a></p>
        <p><a href="/logout">Logout</a></p>
        <p><a href="/session">Visit Counter</a></p>

        <h2>Cookie Management</h2>
        <p><a href="/set-cookie">Set Cookie</a></p>
        <p><a href="/get-cookie">Read Cookie</a></p>
        <p><a href="/delete-cookie">Delete Cookie</a></p>

        <h2>Query Strings</h2>
        <p>
            <a href="/query?name=Anjali&role=Student">
                Query String Example
            </a>
        </p>
    `);
});

// Query string
app.get("/query", (req, res) => {
    const name = req.query.name || "Guest";
    const role = req.query.role || "User";

    res.type("text/plain").send(
        `Welcome ${name}, your role is ${role}`
    );
});

// Create cookie
app.get("/set-cookie", (req, res) => {
    res.cookie("username", "Anjali", {
        maxAge: 3600000,
        httpOnly: true,
        secure: false,
        sameSite: "lax"
    });

    res.send("Cookie has been created.");
});

// Read cookie
app.get("/get-cookie", (req, res) => {
    const username = req.cookies.username;

    res.type("text/plain").send(
        username
            ? `Welcome back, ${username}`
            : "No cookie found."
    );
});

// Delete cookie
app.get("/delete-cookie", (req, res) => {
    res.clearCookie("username");
    res.send("Cookie deleted successfully.");
});

// Session login demonstration
app.get("/login", (req, res) => {
    req.session.username = "Anjali";

    res.send(
        "Session started for Anjali. Login successful."
    );
});

// Session profile
app.get("/profile", (req, res) => {
    if (req.session.username) {
        res.send(
            `Welcome ${req.session.username}`
        );
    } else {
        res.status(401).send(
            "Please login first."
        );
    }
});

// Session logout
app.get("/logout", (req, res) => {
    req.session.destroy(err => {
        if (err) {
            return res.status(500).send(
                "Unable to logout."
            );
        }

        res.clearCookie("connect.sid");
        res.send("Logged out successfully.");
    });
});

// Session visit counter
app.get("/session", (req, res) => {
    req.session.visits =
        (req.session.visits || 0) + 1;

    res.send(
        `You have visited this page ${req.session.visits} time(s).`
    );
});

// Start server
app.listen(PORT, () => {
    console.log(
        `Server running at http://localhost:${PORT}`
    );
});
