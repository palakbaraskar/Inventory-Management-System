import React, { useEffect, useState } from "react";
import "./App.css";

function App() {

  const API = "http://127.0.0.1:8000/products";

  const [products, setProducts] = useState([]);

  const [product, setProduct] = useState({
    name: "",
    description: "",
    price: "",
    quantity: ""
  });

  const [editId, setEditId] = useState(null);

  const [search, setSearch] = useState("");

  const loadProducts = () => {
    fetch(API)
      .then((res) => res.json())
      .then((data) => setProducts(data))
      .catch((err) => console.log(err));
  };

  useEffect(() => {
    loadProducts();
  }, []);

  const handleChange = (e) => {
    setProduct({
      ...product,
      [e.target.name]: e.target.value,
    });
  };

  const addProduct = async () => {

    if (
      product.name === "" ||
      product.description === "" ||
      product.price === "" ||
      product.quantity === ""
    ) {
      alert("Please fill all fields");
      return;
    }

    if (editId) {

      await fetch(`${API}/${editId}`, {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(product),
      });

    } else {

      await fetch(API, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(product),
      });

    }

    setProduct({
      name: "",
      description: "",
      price: "",
      quantity: "",
    });

    setEditId(null);

    loadProducts();
  };  const deleteProduct = async (id) => {

    if (!window.confirm("Are you sure you want to delete this product?"))
      return;

    await fetch(`${API}/${id}`, {
      method: "DELETE",
    });

    loadProducts();
  };

  const editProduct = (item) => {

    setProduct({
      name: item.name,
      description: item.description,
      price: item.price,
      quantity: item.quantity,
    });

    setEditId(item.id);
  };

  const filteredProducts = products.filter((item) =>
    item.name.toLowerCase().includes(search.toLowerCase())
  );

  return (

    <div className="container">

      <h1>📦 Inventory Management System</h1>

      <input
        className="search"
        type="text"
        placeholder="🔍 Search Product..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
      />

      <div className="form">

        <input
          name="name"
          placeholder="Product Name"
          value={product.name}
          onChange={handleChange}
        />

        <input
          name="description"
          placeholder="Description"
          value={product.description}
          onChange={handleChange}
        />

        <input
          type="number"
          name="price"
          placeholder="Price"
          value={product.price}
          onChange={handleChange}
        />

        <input
          type="number"
          name="quantity"
          placeholder="Quantity"
          value={product.quantity}
          onChange={handleChange}
        />

        <button onClick={addProduct}>
          {editId ? "Update Product" : "Add Product"}
        </button>

      </div>

      <table>

        <thead>

          <tr>
            <th>ID</th>
            <th>Product</th>
            <th>Description</th>
            <th>Price</th>
            <th>Quantity</th>
            <th>Action</th>
          </tr>

        </thead>

        <tbody>

          {filteredProducts.length > 0 ? (

            filteredProducts.map((item) => (

              <tr key={item.id}>

                <td>{item.id}</td>
                <td>{item.name}</td>
                <td>{item.description}</td>
                <td>₹ {item.price}</td>
                <td>{item.quantity}</td>

                <td>

                  <button
                    className="edit"
                    onClick={() => editProduct(item)}
                  >
                    Edit
                  </button>

                  <button
                    className="delete"
                    onClick={() => deleteProduct(item.id)}
                  >
                    Delete
                  </button>

                </td>

              </tr>

            ))

          ) : (

            <tr>

              <td colSpan="6">
                No Products Found
              </td>

            </tr>

          )}

        </tbody>

      </table>

    </div>

  );

}

export default App;