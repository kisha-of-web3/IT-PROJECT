/* ==========================================================
   Department Records — small JavaScript touches.
   The app works without this file; it only improves the experience.
   All real checks still happen on the server (forms.py).
   ========================================================== */

document.addEventListener("DOMContentLoaded", function () {

    /* 1. Messages: close button + hide automatically after 5 seconds */
    document.querySelectorAll(".alert").forEach(function (alert) {
        var closeButton = alert.querySelector(".alert-close");
        if (closeButton) {
            closeButton.addEventListener("click", function () {
                alert.remove();
            });
        }
        if (!alert.classList.contains("alert-error")) {
            setTimeout(function () {
                alert.classList.add("fade-out");
                setTimeout(function () { alert.remove(); }, 400);
            }, 5000);
        }
    });

    /* 2. Phone field: only allow digits, +, spaces and dashes while typing */
    var phoneInput = document.getElementById("id_contact_phone");
    if (phoneInput) {
        phoneInput.addEventListener("input", function () {
            phoneInput.value = phoneInput.value.replace(/[^\d+\s-]/g, "");
        });
    }

    /* 3. Stop double-saving: disable the button after the first click */
    document.querySelectorAll("form[method='post']").forEach(function (form) {
        form.addEventListener("submit", function () {
            var button = form.querySelector("button[type='submit']");
            if (button) {
                button.disabled = true;
                button.textContent = "Please wait...";
            }
        });
    });

    /* 4. Search results: highlight the searched text inside department names */
    var searchInput = document.querySelector(".search-form input[name='q']");
    var searchText = searchInput ? searchInput.value.trim() : "";
    if (searchText) {
        document.querySelectorAll(".department-name").forEach(function (heading) {
            var name = heading.textContent;
            var start = name.toLowerCase().indexOf(searchText.toLowerCase());
            if (start === -1) { return; }
            var end = start + searchText.length;
            heading.textContent = "";
            heading.appendChild(document.createTextNode(name.slice(0, start)));
            var mark = document.createElement("mark");
            mark.textContent = name.slice(start, end);
            heading.appendChild(mark);
            heading.appendChild(document.createTextNode(name.slice(end)));
        });
    }
});
