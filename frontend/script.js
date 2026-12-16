
const API_URL = "https://ecommerce-app-01.onrender.com";

// Shopping cart
let cart = JSON.parse(localStorage.getItem("cart")) || [];

// Load products from Flask
async function loadProducts() {
    const productList = document.getElementById("productList");

    if (!productList) return;

    try {
        const response = await fetch(`${API_URL}/products`);

        if (!response.ok) {
            throw new Error("Could not load products");
        }

        const products = await response.json();

        displayProducts(products);

    } catch (error) {
        productList.innerHTML =
            "<p>Unable to load products. Check your backend.</p>";

        console.error(error);
    }
}

// Display products
function displayProducts(products) {
    const productList = document.getElementById("productList");

    if (!productList) return;

    productList.innerHTML = "";

    if (products.length === 0) {
        productList.innerHTML = "<p>No products found.</p>";
        return;
    }

    products.forEach(product => {
        const card = document.createElement("div");
        card.className = "product-card";

        const name = document.createElement("h3");
        name.textContent = product.product_name;

        const price = document.createElement("p");
        price.className = "product-price";
        price.textContent = `₹${product.price}`;

        const stock = document.createElement("p");
        stock.textContent = `Stock: ${product.stock}`;

        // View Details button
        const detailsButton = document.createElement("button");
        detailsButton.textContent = "View Details";

        detailsButton.addEventListener("click", () => {
            window.location.href =
                `product.html?id=${product.product_id}`;
        });

        // Add to Cart button
        const button = document.createElement("button");
        button.textContent = "Add to Cart";

        button.disabled = Number(product.stock) <= 0;

        button.addEventListener("click", () => {
            addToCart(product);
        });

        card.append(name, price, stock, detailsButton, button);
        productList.appendChild(card);
    });
}

// Load categories from Flask
async function loadCategories() {
    const categoryList = document.getElementById("categoryList");

    if (!categoryList) return;

    try {
        const response = await fetch(`${API_URL}/categories`);

        if (!response.ok) {
            throw new Error("Could not load categories");
        }

        const categories = await response.json();

        categoryList.innerHTML = "";

        categories.forEach(category => {
            const card = document.createElement("div");
            card.className = "category-card";
            card.textContent = category.category_name;

            categoryList.appendChild(card);
        });

    } catch (error) {
        categoryList.innerHTML =
            "<p>Unable to load categories.</p>";

        console.error(error);
    }
}

// Search products
async function searchProducts() {
    const searchInput = document.getElementById("searchInput");

    if (!searchInput) return;

    const searchValue = searchInput.value.toLowerCase();

    try {
        const response = await fetch(`${API_URL}/products`);

        if (!response.ok) {
            throw new Error("Search failed");
        }

        const products = await response.json();

        const filteredProducts = products.filter(product =>
            product.product_name.toLowerCase().includes(searchValue)
        );

        displayProducts(filteredProducts);

    } catch (error) {
        console.error("Search error:", error);
    }
}

// Add product to cart
function addToCart(product) {
    const existingItem = cart.find(
        item => item.product_id === product.product_id
    );

    if (existingItem) {
        if (existingItem.quantity >= Number(product.stock)) {
            alert("Not enough stock available.");
            return;
        }

        existingItem.quantity++;
    } else {
        if (Number(product.stock) <= 0) {
            alert("This product is out of stock.");
            return;
        }

        cart.push({
            product_id: product.product_id,
            product_name: product.product_name,
            price: Number(product.price),
            stock: Number(product.stock),
            quantity: 1
        });
    }
    localStorage.setItem("cart", JSON.stringify(cart));
    updateCart();

    alert("Product added to cart!");
}

// Update cart display
function updateCart() {
    cart = JSON.parse(localStorage.getItem("cart")) || [];
    const cartItems = document.getElementById("cartItems");
    const cartCount = document.getElementById("cartCount");
    const cartTotal = document.getElementById("cartTotal");

    let total = 0;
    let count = 0;

    if (cartItems) {
        cartItems.innerHTML = "";

        if (cart.length === 0) {
            cartItems.textContent = "Your cart is empty.";
        }

        cart.forEach(item => {
            const subtotal = item.price * item.quantity;

            total += subtotal;
            count += item.quantity;

            const row = document.createElement("p");

            row.textContent =
                `${item.product_name} - ₹${item.price} × ${item.quantity} = ₹${subtotal}`;

            cartItems.appendChild(row);
        });
    } else {
        cart.forEach(item => {
            total += item.price * item.quantity;
            count += item.quantity;
        });
    }

    if (cartCount) {
        cartCount.textContent = count;
    }

    if (cartTotal) {
        cartTotal.textContent = `Total: ₹${total}`;
    }
}

// Load individual product details
async function loadProductDetails() {
    const details = document.getElementById("productDetails");

    if (!details) return;

    const params = new URLSearchParams(window.location.search);
    const productId = params.get("id");

    if (!productId || !/^\d+$/.test(productId)) {
        details.textContent = "Invalid product ID.";
        return;
    }

    try {
        const response = await fetch(
            `${API_URL}/products/${productId}`
        );

        if (!response.ok) {
            throw new Error("Product not found");
        }

        const product = await response.json();

        details.innerHTML = "";

        const name = document.createElement("h2");
        name.textContent = product.product_name;

        const price = document.createElement("h3");
        price.className = "product-price";
        price.textContent = `Price: ₹${product.price}`;

        const stock = document.createElement("p");
        stock.textContent = `Available Stock: ${product.stock}`;

        const button = document.createElement("button");
        button.className = "checkout-btn";
        button.textContent = "Add to Cart";
        button.disabled = Number(product.stock) <= 0;

        button.addEventListener("click", () => {
            addToCart(product);
        });

        details.append(name, price, stock, button);

    } catch (error) {
        details.textContent = "Unable to load product details.";
        console.error(error);
    }
}

// Checkout placeholder
function checkout() {
    if (cart.length === 0) {
        alert("Your cart is empty!");
        return;
    }

    alert("Your cart is ready. Checkout API will be connected next.");
}

// Initialize page
document.addEventListener("DOMContentLoaded", () => {
    loadProducts();
    loadCategories();
    loadProductDetails();
    updateCart();
});
