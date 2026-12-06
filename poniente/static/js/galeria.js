const principal = document.getElementById("imagen-principal");
const miniaturas = document.querySelectorAll(".galeria img");

miniaturas.forEach(function (miniatura) {
    miniatura.addEventListener("click", function () {
        principal.src = miniatura.src;
        principal.alt = miniatura.alt;

        miniaturas.forEach(function (otra) {
            otra.classList.remove("activa");
        });
        miniatura.classList.add("activa");
    });
});