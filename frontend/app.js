const resources = {
    education: {
        title: "학력 관리",
        description: "학교, 전공, 학점 및 재학 상태를 관리합니다.",
        path: "/educations",
        id: "education_id",
        columns: [
            "school_name", "major", "admission_date",
            "graduation_date", "gpa", "status"
        ],
        fields: [
            ["school_name", "학교명", "text", true],
            ["major", "전공", "text", false],
            ["admission_date", "입학일", "date", true],
            ["graduation_date", "졸업일", "date", false],
            ["gpa", "학점", "number", false],
            ["status", "학적 상태", "text", true]
        ]
    },

    certification: {
        title: "자격증 관리",
        description: "취득한 자격증과 유효기간을 관리합니다.",
        path: "/certifications",
        id: "certification_id",
        columns: [
            "name", "issuer", "acquired_date",
            "expiration_date", "certificate_number"
        ],
        fields: [
            ["name", "자격증명", "text", true],
            ["issuer", "발급기관", "text", true],
            ["acquired_date", "취득일", "date", true],
            ["expiration_date", "만료일", "date", false],
            ["certificate_number", "자격증 번호", "text", false]
        ]
    },

    language: {
        title: "어학 관리",
        description: "어학 시험 점수와 등급을 관리합니다.",
        path: "/languages",
        id: "language_id",
        columns: [
            "test_name", "score", "grade",
            "test_date", "expiration_date"
        ],
        fields: [
            ["test_name", "시험명", "text", true],
            ["score", "점수", "number", false],
            ["grade", "등급", "text", false],
            ["test_date", "응시일", "date", true],
            ["expiration_date", "만료일", "date", false]
        ]
    },

    award: {
        title: "수상 관리",
        description: "수상 이력과 수여기관을 관리합니다.",
        path: "/awards",
        id: "award_id",
        columns: [
            "name", "organization",
            "award_date", "description"
        ],
        fields: [
            ["name", "수상명", "text", true],
            ["organization", "수여기관", "text", true],
            ["award_date", "수상일", "date", true],
            ["description", "수상 내용", "textarea", false]
        ]
    },

    experience: {
        title: "경험 관리",
        description: "프로젝트, 연구 및 학내외 활동을 관리합니다.",
        path: "/experiences",
        id: "experience_id",
        columns: [
            "type", "title", "organization",
            "start_date", "end_date", "role"
        ],
        fields: [
            ["type", "경험 유형", "text", true],
            ["title", "활동명", "text", true],
            ["organization", "소속기관", "text", false],
            ["start_date", "시작일", "date", true],
            ["end_date", "종료일", "date", false],
            ["role", "담당 역할", "text", false],
            ["description", "활동 내용", "textarea", false],
            ["achievement", "주요 성과", "textarea", false]
        ]
    },

    post: {
        title: "채용 공고 관리",
        description: "기업별 채용 공고와 지원 상태를 관리합니다.",
        path: "/posts",
        id: "post_id",
        columns: [
            "company_name", "position", "deadline", "status"
        ],
        fields: [
            ["company_name", "기업명", "text", true],
            ["position", "지원 직무", "text", true],
            ["deadline", "지원 마감일", "date", false],
            ["status", "지원 상태", "select", true],
            ["url", "공고 URL", "text", false],
            ["description", "공고 내용", "textarea", false]
        ]
    },

    essay: {
        title: "자기소개서 관리",
        description: "채용 공고별 자기소개서 문항과 답변을 관리합니다.",
        id: "essay_id",
        columns: [
            "question", "answer", "character_limit"
        ],
        fields: [
            ["question", "자기소개서 문항", "textarea", true],
            ["answer", "답변", "textarea", false],
            ["character_limit", "글자 수 제한", "number", false]
        ]
    }
};

let currentResource = "education";
let selectedPostId = null;
let editingId = null;

const dialog = document.getElementById("form-dialog");
const form = document.getElementById("data-form");

function getConfig() {
    return resources[currentResource];
}

function getPath() {
    if (currentResource === "essay") {
        return `/posts/${selectedPostId}/essays`;
    }

    return getConfig().path;
}

async function request(path, method = "GET", data = null) {
    const options = {
        method: method,
        headers: {
            "Content-Type": "application/json"
        }
    };

    if (data !== null) {
        options.body = JSON.stringify(data);
    }

    const response = await fetch(path, options);

    if (!response.ok) {
        const error = await response.json().catch(() => ({}));

        let detail = error.detail || "요청 처리에 실패했습니다.";

        if (Array.isArray(detail)) {
            detail = detail.map(item =>
                `${item.loc.join(".")}: ${item.msg}`
            ).join("\n");
        }

        throw new Error(detail);
    }

    if (response.status === 204) {
        return null;
    }

    return await response.json();
}

function showMessage(message, isError = false) {
    const element = document.getElementById("message");

    element.textContent = message;
    element.classList.toggle("error", isError);
    element.hidden = false;
}

function clearMessage() {
    document.getElementById("message").hidden = true;
}

function getLabel(fieldName) {
    const field = getConfig().fields.find(
        item => item[0] === fieldName
    );

    return field ? field[1] : fieldName;
}

function renderTable(data) {
    const config = getConfig();
    const head = document.getElementById("table-head");
    const body = document.getElementById("table-body");

    head.replaceChildren();
    body.replaceChildren();

    const headerRow = document.createElement("tr");

    for (const column of config.columns) {
        const th = document.createElement("th");
        th.textContent = getLabel(column);
        headerRow.appendChild(th);
    }

    const actionHeader = document.createElement("th");
    actionHeader.textContent = "관리";
    headerRow.appendChild(actionHeader);

    head.appendChild(headerRow);

    document.getElementById("total-count").textContent =
        data.length;

    if (data.length === 0) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = config.columns.length + 1;
        cell.className = "empty";
        cell.textContent = "등록된 데이터가 없습니다.";

        row.appendChild(cell);
        body.appendChild(row);

        return;
    }

    for (const item of data) {
        const row = document.createElement("tr");

        for (const column of config.columns) {
            const cell = document.createElement("td");

            let value = item[column];

            if (value === null || value === undefined) {
                value = "-";
            }

            if (typeof value === "string" && value.length > 80) {
                value = value.slice(0, 80) + "...";
            }

            cell.textContent = value;
            row.appendChild(cell);
        }

        const actions = document.createElement("td");
        actions.className = "actions";

        const editButton = document.createElement("button");
        editButton.textContent = "수정";
        editButton.className = "secondary";
        editButton.onclick = () => editItem(item[config.id]);

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "삭제";
        deleteButton.className = "danger";
        deleteButton.onclick = () => deleteItem(item[config.id]);

        actions.append(editButton, deleteButton);
        row.appendChild(actions);

        body.appendChild(row);
    }
}

async function loadData() {
    const resource = currentResource;
    const postId = selectedPostId;

    try {
        if (resource === "essay" && !postId) {
            renderTable([]);
            return;
        }

        const data = await request(getPath());

        if (resource !== currentResource ||
            postId !== selectedPostId) {
            return;
        }

        renderTable(data);

    } catch (error) {
        showMessage(error.message, true);
    }
}

function openForm(data = null) {
    const config = getConfig();

    editingId = data ? data[config.id] : null;

    document.getElementById("form-title").textContent =
        config.title + (data ? " 수정" : " 등록");

    document.getElementById("form-error").textContent = "";

    const container = document.getElementById("form-fields");
    container.replaceChildren();

    for (const [name, label, type, required] of config.fields) {
        const field = document.createElement("div");
        field.className = "field";

        const labelElement = document.createElement("label");
        labelElement.htmlFor = name;
        labelElement.textContent = label + (required ? " *" : "");

        let input;

        if (type === "textarea") {
            input = document.createElement("textarea");

        } else if (type === "select") {
            input = document.createElement("select");

            const statuses = [
                "지원 예정",
                "지원 완료",
                "서류 합격",
                "면접 진행",
                "최종 합격",
                "불합격"
            ];

            if (data?.[name] && !statuses.includes(data[name])) {
                statuses.push(data[name]);
            }

            for (const status of statuses) {
                const option = document.createElement("option");
                option.value = status;
                option.textContent = status;
                input.appendChild(option);
            }

        } else {
            input = document.createElement("input");
            input.type = type;
        }

        input.name = name;
        input.id = name;
        input.required = required;

        if (type === "number") {
            input.step = "any";
        }

        if (name === "gpa") {
            input.min = 0;
            input.max = 4.5;
            input.step = 0.01;
        }

        if (name === "score") {
            input.min = 0;
        }

        if (name === "character_limit") {
            input.min = 1;
            input.step = 1;
        }

        if (data && data[name] !== null &&
            data[name] !== undefined) {
            input.value = data[name];
        }

        field.append(labelElement, input);
        container.appendChild(field);

        if (name === "answer") {
            const counter = document.createElement("div");
            counter.id = "character-count";
            counter.className = "character-count";
            field.appendChild(counter);
        }
    }

    if (currentResource === "essay") {
        document.getElementById("answer")
            .addEventListener("input", updateCharacterCount);

        document.getElementById("character_limit")
            .addEventListener("input", updateCharacterCount);

        updateCharacterCount();
    }

    dialog.showModal();
}

async function editItem(id) {
    try {
        const data = await request(`${getPath()}/${id}`);
        openForm(data);

    } catch (error) {
        showMessage(error.message, true);
    }
}

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const config = getConfig();
    const data = {};

    for (const [name, label, type] of config.fields) {
        const value = document.getElementById(name).value;

        if (value === "") {
            data[name] = null;

        } else if (type === "number") {
            data[name] = Number(value);

        } else {
            data[name] = value;
        }
    }

    const isEditing = editingId !== null;

    const path = isEditing
        ? `${getPath()}/${editingId}`
        : getPath();

    const method = isEditing ? "PUT" : "POST";

    const submitButton = form.querySelector(
        'button[type="submit"]'
    );

    submitButton.disabled = true;

    try {
        await request(path, method, data);

        dialog.close();

        showMessage(
            isEditing
                ? "데이터가 수정되었습니다."
                : "데이터가 등록되었습니다."
        );

        await loadData();

    } catch (error) {
        document.getElementById("form-error").textContent =
            error.message;

    } finally {
        submitButton.disabled = false;
    }
});

async function deleteItem(id) {
    const message = currentResource === "post"
        ? "채용 공고를 삭제하면 관련 자기소개서도 삭제됩니다. 삭제하시겠습니까?"
        : "해당 데이터를 삭제하시겠습니까?";

    if (!confirm(message)) {
        return;
    }

    try {
        await request(`${getPath()}/${id}`, "DELETE");

        showMessage("데이터가 삭제되었습니다.");

        await loadData();

    } catch (error) {
        showMessage(error.message, true);
    }
}

async function loadPosts() {
    const posts = await request("/posts");

    const select = document.getElementById("post-select");
    select.replaceChildren();

    if (posts.length === 0) {
        const option = document.createElement("option");

        option.textContent = "등록된 채용 공고가 없습니다.";
        option.value = "";

        select.appendChild(option);

        selectedPostId = null;

        select.disabled = true;
        document.getElementById("add-button").disabled = true;

        return;
    }

    select.disabled = false;
    document.getElementById("add-button").disabled = false;

    for (const post of posts) {
        const option = document.createElement("option");

        option.value = post.post_id;
        option.textContent =
            `${post.company_name} - ${post.position}`;

        select.appendChild(option);
    }

    selectedPostId = Number(select.value);
}

document.getElementById("post-select")
    .addEventListener("change", async function (event) {
        selectedPostId = Number(event.target.value) || null;

        clearMessage();

        await loadData();
    });

function updateCharacterCount() {
    const answer = document.getElementById("answer").value;

    const limit = Number(
        document.getElementById("character_limit").value
    );

    const count = Array.from(answer).length;
    const counter = document.getElementById("character-count");

    counter.textContent = limit
        ? `${count} / ${limit}자`
        : `${count}자`;

    counter.classList.toggle(
        "exceeded",
        limit > 0 && count > limit
    );
}

async function changeResource(resource) {
    currentResource = resource;
    selectedPostId = null;
    editingId = null;

    const config = getConfig();

    clearMessage();

    document.getElementById("page-title").textContent =
        config.title;

    document.getElementById("page-description").textContent =
        config.description;

    document.querySelectorAll(".menu").forEach(button => {
        button.classList.toggle(
            "active",
            button.dataset.resource === resource
        );
    });

    const postSelector = document.getElementById("post-selector");
    const addButton = document.getElementById("add-button");

    postSelector.hidden = resource !== "essay";
    addButton.disabled = resource === "essay";

    renderTable([]);

    try {
        if (resource === "essay") {
            await loadPosts();
        }

        await loadData();

    } catch (error) {
        showMessage(error.message, true);
    }
}

document.querySelectorAll(".menu").forEach(button => {
    button.addEventListener("click", async function () {
        await changeResource(button.dataset.resource);
    });
});

document.getElementById("add-button")
    .addEventListener("click", () => openForm());

document.getElementById("close-button")
    .addEventListener("click", () => dialog.close());

document.getElementById("cancel-button")
    .addEventListener("click", () => dialog.close());

changeResource("education");