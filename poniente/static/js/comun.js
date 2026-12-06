/*
 * Mejoras generales con jQuery (se carga en todas las páginas)
 * ------------------------------------------------------------
 *  - Botón "volver arriba" que aparece al bajar por la página.
 *  - Buscador: no deja buscar si la caja está vacía.
 *  - Menú: marca el enlace de la sección en la que estamos.
 */
$(function () {

    // ---------- botón volver arriba ----------

    // Lo creamos con jQuery y lo dejamos oculto al principio
    var $arriba = $("<button>", {
        type: "button",
        id: "volver-arriba",
        text: "▲",
        title: "Volver arriba",
        "aria-label": "Volver arriba"
    }).hide().appendTo("body");

    // Al hacer scroll: si hemos bajado más de 300px se muestra
    $(window).on("scroll", function () {
        if ($(this).scrollTop() > 300) {
            $arriba.fadeIn(200);
        } else {
            $arriba.fadeOut(200);
        }
    });

    // Al hacer click subimos poco a poco con animate
    $arriba.on("click", function () {
        $("html, body").animate({ scrollTop: 0 }, 500);
    });

    // ---------- buscador ----------

    $(".buscador").on("submit", function (evento) {
        var $caja = $(this).find("[name=q]");
        if ($caja.val().trim() === "") {
            evento.preventDefault();
            $caja.addClass("campo-error")
                .attr("placeholder", "Escribe algo para buscar")
                .focus();
        }
    });

    // En cuanto el usuario escribe, quitamos el borde rojo
    $(".buscador [name=q]").on("input", function () {
        $(this).removeClass("campo-error");
    });

    // ---------- menú: sección actual ----------

    var ruta = window.location.pathname;
    $("header nav a").each(function () {
        var href = $(this).attr("href");
        // "/" solo cuenta en la portada; el resto si la ruta empieza igual
        if ((href === "/" && ruta === "/") || (href !== "/" && ruta.indexOf(href) === 0)) {
            $(this).addClass("actual");
        }
    });
});
