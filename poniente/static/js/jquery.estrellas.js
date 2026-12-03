/*
 * Plugin de jQuery: $.fn.estrellas()
 * ----------------------------------
 * Convierte un <input type="number"> (nota de 1 a 5) en 5 estrellas
 * clicables. El input sigue existiendo (oculto) para que el formulario
 * envíe el valor igual que antes.
 *
 * Uso:  $("#id_nota").estrellas();          // crear las estrellas
 *       $("#id_nota").estrellas("reset");   // volver a 0 estrellas
 */
(function ($) {

    $.fn.estrellas = function (accion) {

        // Método "reset": vaciar la selección
        if (accion === "reset") {
            return this.each(function () {
                $(this).val("").trigger("change");
            });
        }

        // return this.each(...) aplica el plugin a cada elemento
        // y devuelve la selección para poder encadenar
        return this.each(function () {
            var $input = $(this);

            // Caja donde van las 5 estrellas
            var $caja = $("<span>", { "class": "selector-estrellas" });

            for (var i = 1; i <= 5; i++) {
                $("<button>", {
                    type: "button",
                    "class": "estrella",
                    text: "★",
                    title: i + " de 5",
                    "data-valor": i
                }).appendTo($caja);
            }

            // Pintar en dorado las estrellas hasta "valor"
            function pintar(valor) {
                $caja.children().each(function () {
                    $(this).toggleClass("activa", $(this).data("valor") <= valor);
                });
            }

            // Delegación de eventos: un solo manejador en la caja
            // sirve para las 5 estrellas
            $caja
                .on("mouseenter", ".estrella", function () {
                    pintar($(this).data("valor"));
                })
                .on("mouseleave", function () {
                    pintar(Number($input.val()) || 0);
                })
                .on("click", ".estrella", function () {
                    $input.val($(this).data("valor")).trigger("change");
                });

            // Cuando cambia el valor (click o reset), repintamos
            $input.on("change", function () {
                pintar(Number($input.val()) || 0);
            });

            // Ocultamos el input y ponemos las estrellas detrás
            $input.hide().after($caja);
            pintar(Number($input.val()) || 0);
        });
    };

}(jQuery));