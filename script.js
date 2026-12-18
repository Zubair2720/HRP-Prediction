
const form = document.getElementById("rentForm");
const result = document.getElementById("result");
const button = document.getElementById("predictBtn");

form.addEventListener("submit", async function(event) {

    event.preventDefault();

    const houseData = {

        "BHK": Number(document.getElementById("bhk").value),

        "Size": Number(document.getElementById("size").value),

        "Bathroom": Number(document.getElementById("bathroom").value),

        "Floor": document.getElementById("floor").value,

        "Area Type": document.getElementById("areaType").value,

        "Area Locality": document.getElementById("locality").value,

        "City": document.getElementById("city").value,

        "Furnishing Status": document.getElementById("furnishing").value,

        "Tenant Preferred": document.getElementById("tenant").value,

        "Point of Contact": document.getElementById("contact").value
    };

    button.disabled = true;
    button.innerText = "Predicting...";

    result.classList.remove("hidden");
    result.innerHTML = "<p>Processing your request...</p>";

    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(houseData)

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Prediction failed");
        }

        result.innerHTML = `
            <h3>Predicted House Rent</h3>
            <h2>₹ ${Number(data.Predicted_Rent).toLocaleString("en-IN")}</h2>
            <p>Estimated Monthly Rent</p>
        `;

    }

    catch(error) {

        result.innerHTML = `
            <h3>Prediction Error</h3>
            <p>${error.message}</p>
        `;

    }

    finally {

        button.disabled = false;
        button.innerText = "Predict Rent";

    }

});
