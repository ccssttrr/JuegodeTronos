/*
 * Filtro de personajes con jQuery + AJAX (E4b - jQuery avanzado)
 * --------------------------------------------------------------
 *  - Al cambiar un desplegable se piden los personajes con $.getJSON.
 *  - Las tarjetas se vuelven a construir agrupadas por casa, sin recargar.
 *  - "Quitar filtros" limpia los desplegables sin recargar.
 */
$(function () {

    var $form = $("#form-filtros");
    if ($form.length === 0) { return; }       

    var $resultados = $("#resultados-personajes");
    var $quitar = $("#quitar-filtros");

    // ---------- construir el HTML con jQuery ----------

    // Una tarjeta de personaje, igual que la de la plantilla.
    // Las URLs siguen el mismo formato que urls.py (/personajes/<id>/)
    function crearTarjeta(p) {
        var url = "/personajes/" + p.id + "/";
        var $tarjeta = $("<article>", { "class": "tarjeta" });

        var $enlaceImagen = $("<a>", { href: url }).appendTo($tarjeta);
        if (p.imagen) {
            $("<img>", { src: p.imagen, alt: "Imagen de " + p.nombre }).appendTo($enlaceImagen);
        } else {
            $("<span>", { "class": "sin-imagen", text: p.nombre }).appendTo($enlaceImagen);
        }

        $("<h3>").append($("<a>", { href: url, text: p.nombre })).appendTo($tarjeta);
        $("<p>").text(p.descripcion).appendTo($tarjeta);
        $("<p>", { "class": "etiqueta", text: "Temporadas: " + p.num_temporadas }).appendTo($tarjeta);
        return $tarjeta;
    }

   
    function pintar(personajes, filtrando) {
        $resultados.empty();

        if (personajes.length === 0) {
            var mensaje = filtrando ? "Ningún personaje cumple estos filtros." : "Todavía no hay personajes.";
            $("<p>").text(mensaje).appendTo($resultados);
            return;
        }

        var n = personajes.length;
        if (filtrando) {
            $("<p>").text("Se han encontrado " + n + " personaje" + (n === 1 ? "" : "s") + " con estos filtros.").appendTo($resultados);
        } else {
            $("<p>").text("Hay " + n + " personajes repartidos entre las grandes casas de Poniente.").appendTo($resultados);
        }

        
        var casaActual = null;
        var $tarjetas = null;
        $.each(personajes, function (i, p) {
            if (p.casa_id !== casaActual) {
                casaActual = p.casa_id;
                var $grupo = $("<section>", { "class": "grupo-casa" }).appendTo($resultados);
                $("<h2>").append($("<a>", {
                    href: "/casas/" + p.casa_id + "/",
                    text: "Casa " + p.casa_nombre
                })).appendTo($grupo);
                $tarjetas = $("<div>", { "class": "tarjetas" }).appendTo($grupo);
            }
            crearTarjeta(p).appendTo($tarjetas);
        });
    }

    // ---------- pedir los datos al servidor ----------

    function filtrar() {
        
        var filtrando = $form.find("select").filter(function () {
            return $(this).val() !== "";
        }).length > 0;

        $resultados.fadeTo(150, 0.3);         

        
        $.getJSON($form.data("api"), $form.serialize())
            .done(function (respuesta) {
                pintar(respuesta.personajes, filtrando);
                $quitar.prop("hidden", !filtrando);
            })
            .fail(function () {
                $resultados.empty();
                $("<p>", { "class": "error", text: "No se han podido cargar los personajes." }).appendTo($resultados);
            })
            .always(function () {
                $resultados.fadeTo(200, 1);
            });
    }

    // ---------- eventos ----------

   
    $form.on("change", "select", filtrar);

    
    // Por si se pulsa Enter dentro del formulario: no recargamos la página
    $form.on("submit", function (evento) {
        evento.preventDefault();
        filtrar();
    });

    
    $quitar.on("click", function (evento) {
        evento.preventDefault();
        $form.find("select").val("");
        filtrar();
    });
});