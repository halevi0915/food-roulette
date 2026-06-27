async function loadItems() {

    const res = await fetch("/items");
    const items = await res.json();
    const container = document.getElementById("items");
    container.innerHTML = "";

    items.forEach(item => {
        const div = document.createElement("div");
        div.className = "item";
        div.innerHTML = `
            <div>
                <strong>${item.name}</strong><br>
                <span class="category">${item.category}</span>
            </div>

            <button
                class="delete"
                onclick="deleteItem(${item.id})">
                Törlés
            </button>
        `;
        container.appendChild(div);
    });
}

async function addItem() {

    const name = document.getElementById("name").value;
    const category = document.getElementById("category").value;

    await fetch("/items", {
        method: "POST",
        headers: { "Content-Type": "application/json" },

        body: JSON.stringify({
            name,
            category
        })
    });

    document.getElementById("name").value = "";
    document.getElementById("category").value = "";
    loadItems();
}

async function deleteItem(id) {
    await fetch(`/items?item_id=${id}`, { method: "DELETE" });
    loadItems();
}

async function rollItem() {

    const category = document.getElementById("rollCategory").value;

    const res = await fetch(`/roll?category=${category}`, {
        method: "GET",
        headers: { "Content-Type": "application/json" },
    });

    if (!res.ok) {
        document.getElementById("result").innerText = "Nincs találat!";
        return;
    }

    const item = await res.json();
    document.getElementById("result").innerText = item.name;
}

loadItems();