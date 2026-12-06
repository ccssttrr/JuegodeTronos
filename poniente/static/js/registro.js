// Cogemos el formulario y el párrafo donde mostraremos el error
const formulario = document.getElementById("form-registro");
const mensajeError = document.getElementById("error-email");

// Cuando se intenta enviar el formulario...
formulario.addEventListener("submit", function (event) {
    const email = document.getElementById("email").value;

    if (!email.endsWith("@gmail.com")) {
        // El email no termina en @gmail.com: cancelamos el envío
        event.preventDefault();
        mensajeError.textContent = "El email tiene que terminar en @gmail.com";
    } else {
        // Email correcto: borramos el mensaje y el formulario se envía
        mensajeError.textContent = "";
    }
});

