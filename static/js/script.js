function predict() {
let formData = new FormData();
formData.append("image", document.getElementById("image").files[0]);
formData.append("language", document.getElementById("language").value);


fetch("/predict", { method: "POST", body: formData })
.then(res => res.json())
.then(data => {
document.getElementById("result").innerHTML =
`<h2>${data.animal}</h2><p>${data.info}</p><b>${data.fact}</b>`;
});
}