/*
 * Validación del formulario de registro con jQuery
 * ------------------------------------------------
 *  - Se comprueba cada campo al salir de él (blur).
 *  - Si un campo tiene error, se vuelve a comprobar mientras se escribe,
 *    así el mensaje desaparece en cuanto está bien.
 *  - Al enviar se comprueban todos; si hay alguno mal no se envía.
 */
$(function () {

    var $form = $("#form-registro");
    if ($form.length === 0) { return; }

    // Comprueba un campo (nombre, edad o email) y muestra su error.
    // Devuelve true si está bien.
    function comprobar(campo) {
        var valor = $("#" + campo).val().trim();
        var mensaje = "";

        if (campo === "nombre" && valor.length < 2) {
            mensaje = "Escribe un nombre (mínimo 2 caracteres).";
        }
        if (campo === "edad") {
            var edad = Number(valor);
            if (valor === "" || edad < 1 || edad > 120) {
                mensaje = "La edad tiene que estar entre 1 y 120.";
            }
        }
        if (campo === "email" && !valor.endsWith("@gmail.com")) {
            mensaje = "El email tiene que terminar en @gmail.com";
        }

        $("#error-" + campo).text(mensaje);
        $("#" + campo).toggleClass("campo-error", mensaje !== "");
        return mensaje === "";
    }

    // Al salir de un campo
    $form.on("blur", "input[id]", function () {
        comprobar(this.id);
    });

    // Mientras se escribe, solo en los campos que ya tienen error
    $form.on("input", ".campo-error", function () {
        comprobar(this.id);
    });

    $form.on("submit", function (evento) {
        var correcto = true;
        $.each(["nombre", "edad", "email"], function (i, campo) {
            if (!comprobar(campo)) { correcto = false; }
        });

        if (!correcto) {
            evento.preventDefault();
            // Llevamos el cursor al primer campo con error
            $form.find(".campo-error").first().focus();
        }
    });
});
