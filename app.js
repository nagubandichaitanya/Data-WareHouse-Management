const searchInput = document.getElementById("product-search");
const table = document.getElementById("products-table");

if (searchInput && table) {
    searchInput.addEventListener("input", () => {
        const query = searchInput.value.toLowerCase();
        const rows = table.querySelectorAll("tbody tr");

        rows.forEach((row) => {
            const text = row.innerText.toLowerCase();
            row.style.display = text.includes(query) ? "" : "none";
        });
    });
}
