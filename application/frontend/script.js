const API = "/api/employees";

let employees = [];
let editingId = null;
let notificationTimer;

const $ = id => document.getElementById(id);

const dialog = $("employee-dialog");

/* API communication */

async function request(url, options = {}) {

    const response = await fetch(url, options);

    if (!response.ok) {

        let message = `Request failed: ${response.status}`;

        try {
            const error = await response.json();

            if (typeof error.detail === "string") {
                message = error.detail;
            }
        } catch {
            // Use default error message
        }

        throw new Error(message);
    }

    if (response.status === 204) {
        return null;
    }

    return response.json();
}

/* Notifications */

function notify(message, error = false) {

    const notification = $("notification");

    clearTimeout(notificationTimer);

    notification.textContent = message;

    notification.style.background =
        error ? "#dc2626" : "#15803d";

    notification.hidden = false;

    notificationTimer = setTimeout(() => {
        notification.hidden = true;
    }, 4000);
}

/* System health check */

async function checkHealth() {

    const status = $("system-status");

    try {

        await request("/ready");

        status.textContent = "● System Online";
        status.style.color = "#15803d";

    } catch {

        status.textContent = "● System Unavailable";
        status.style.color = "#dc2626";
    }
}

/* Retrieve employees */

async function loadEmployees() {

    try {

        employees = await request(API);

        updateStatistics();
        updateDepartments();
        renderEmployees();

    } catch (error) {

        notify(error.message, true);
    }
}

/* Dashboard statistics */

function updateStatistics() {

    $("total-count").textContent = employees.length;

    $("active-count").textContent =
        employees.filter(
            employee => employee.status === "Active"
        ).length;

    $("inactive-count").textContent =
        employees.filter(
            employee => employee.status === "Inactive"
        ).length;
}

/* Department filter */

function updateDepartments() {

    const select = $("department-filter");
    const previous = select.value;

    const departments = [
        ...new Set(
            employees.map(employee => employee.department)
        )
    ].sort();

    select.replaceChildren(
        new Option("All Departments", "")
    );

    departments.forEach(department => {

        select.add(
            new Option(department, department)
        );
    });

    if (departments.includes(previous)) {
        select.value = previous;
    }
}

/* Render employee table */

function renderEmployees() {

    const search = $("search").value.toLowerCase();

    const department = $("department-filter").value;

    const filtered = employees.filter(employee => {

        const searchable = [
            employee.name,
            employee.email,
            employee.department,
            employee.position
        ].join(" ").toLowerCase();

        return searchable.includes(search) &&
            (!department ||
                employee.department === department);
    });

    const table = $("employee-table");

    table.replaceChildren();

    if (filtered.length === 0) {

        const row = table.insertRow();
        const cell = row.insertCell();

        cell.colSpan = 7;
        cell.textContent = "No employees found.";
        cell.style.textAlign = "center";

        return;
    }

    filtered.forEach(employee => {

        const row = table.insertRow();

        [
            employee.id,
            employee.name,
            employee.email,
            employee.department,
            employee.position
        ].forEach(value => {

            const cell = row.insertCell();
            cell.textContent = value;
        });

        const statusCell = row.insertCell();

        const badge = document.createElement("span");

        badge.className = employee.status === "Active"
            ? "status active"
            : "status inactive";

        badge.textContent = employee.status;

        statusCell.appendChild(badge);

        const actions = row.insertCell();

        const editButton = document.createElement("button");

        editButton.textContent = "Edit";
        editButton.className = "edit-button";

        editButton.onclick = () => openForm(employee);

        const deleteButton = document.createElement("button");

        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-button";

        deleteButton.onclick = () => deleteEmployee(employee);

        actions.append(editButton, deleteButton);
    });
}

/* Add or edit employee form */

function openForm(employee = null) {

    $("employee-form").reset();

    editingId = employee ? employee.id : null;

    $("form-title").textContent = employee
        ? "Edit Employee"
        : "Add Employee";

    if (employee) {

        $("name").value = employee.name;
        $("email").value = employee.email;
        $("department").value = employee.department;
        $("position").value = employee.position;
        $("status").value = employee.status;
    }

    dialog.showModal();
}

/* Create or update employee */

async function saveEmployee(event) {

    event.preventDefault();

    const employee = {

        name: $("name").value.trim(),
        email: $("email").value.trim(),
        department: $("department").value.trim(),
        position: $("position").value.trim(),
        status: $("status").value
    };

    const isEditing = editingId !== null;

    const url = isEditing
        ? `${API}/${editingId}`
        : API;

    const method = isEditing ? "PUT" : "POST";

    const button = $("save-button");

    button.disabled = true;

    try {

        await request(url, {

            method,

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(employee)
        });

        dialog.close();

        notify(
            isEditing
                ? "Employee updated successfully"
                : "Employee created successfully"
        );

        await loadEmployees();

    } catch (error) {

        notify(error.message, true);

    } finally {

        button.disabled = false;
    }
}

/* Delete employee */

async function deleteEmployee(employee) {

    const confirmed = confirm(
        `Delete employee ${employee.name}?`
    );

    if (!confirmed) {
        return;
    }

    try {

        await request(`${API}/${employee.id}`, {
            method: "DELETE"
        });

        notify("Employee deleted successfully");

        await loadEmployees();

    } catch (error) {

        notify(error.message, true);
    }
}

/* Event listeners */

$("add-button").addEventListener(
    "click", () => openForm()
);

$("cancel-button").addEventListener(
    "click", () => dialog.close()
);

$("employee-form").addEventListener(
    "submit", saveEmployee
);

$("search").addEventListener(
    "input", renderEmployees
);

$("department-filter").addEventListener(
    "change", renderEmployees
);

/* Application initialization */

checkHealth();

loadEmployees();

setInterval(checkHealth, 30000);
