/*
 * Galería de la casa con jQuery
 * -----------------------------
 * Al pulsar una miniatura, la imagen principal cambia con un fundido
 * (fadeOut + fadeIn) y la miniatura queda marcada como activa.
 */
$(function () {

    var $principal = $("#imagen-principal");
    var $miniaturas = $(".galeria img");

    $miniaturas.on("click", function () {
        var $miniatura = $(this);

        // Si ya es la que se está viendo no hacemos nada
        if ($miniatura.hasClass("activa")) { return; }

        $miniaturas.removeClass("activa");
        $miniatura.addClass("activa");

        // stop() evita que se acumulen animaciones si se pulsa muy rápido
        $principal.stop(true, true).fadeOut(150, function () {
            $principal.attr({
                src: $miniatura.attr("src"),
                alt: $miniatura.attr("alt")
            }).fadeIn(250);
        });
    });
});
