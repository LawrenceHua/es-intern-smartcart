/**
 * SmartCart Frontend
 * TODO: Implement shopping list, nutrition, and recipe features
 */

let shoppingList = [];

function showTab(tabName) {
    document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
    document.querySelectorAll('.tab').forEach(el => el.classList.remove('active'));
    document.getElementById(tabName + '-tab').classList.add('active');
    event.target.classList.add('active');
}

function addItem() {
    const input = document.getElementById('itemInput');
    const name = input.value.trim();
    if (!name) return;

    shoppingList.push({ name, checked: false });
    input.value = '';
    renderList();
}

function renderList() {
    const container = document.getElementById('shoppingList');
    if (shoppingList.length === 0) {
        container.innerHTML = '<p class="empty-state">Your shopping list is empty.</p>';
        return;
    }
    container.innerHTML = shoppingList.map((item, i) => `
        <div class="list-item" style="padding: 0.75rem; border-bottom: 1px solid #eee; display: flex; align-items: center; gap: 0.5rem;">
            <input type="checkbox" ${item.checked ? 'checked' : ''} onchange="toggleItem(${i})">
            <span style="${item.checked ? 'text-decoration: line-through; color: #999;' : ''}">${item.name}</span>
        </div>
    `).join('');
}

function toggleItem(index) {
    shoppingList[index].checked = !shoppingList[index].checked;
    renderList();
}

async function getRecipes() {
    // TODO: Call /api/recipes/suggest with shopping list items
    const items = shoppingList.map(i => i.name);
    document.getElementById('recipeList').innerHTML = '<p>Loading recipes...</p>';

    try {
        const res = await fetch('/api/recipes/suggest', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(items)
        });
        const data = await res.json();
        // TODO: Render recipes
    } catch (err) {
        document.getElementById('recipeList').innerHTML = '<p>Error loading recipes</p>';
    }
}

// Init
document.getElementById('itemInput').addEventListener('keypress', e => {
    if (e.key === 'Enter') addItem();
});
