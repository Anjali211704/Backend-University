
document.addEventListener("DOMContentLoaded", function () {

    const titleInput = document.querySelector("#title");

    if (titleInput) {
        titleInput.focus();
    }

    const deleteForms = document.querySelectorAll(".delete-form");

    deleteForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            if (!window.confirm("Are you sure you want to delete this task?")) {
                event.preventDefault();
            }

        });

    });

    console.log("Task Tracker JavaScript loaded.");

});
