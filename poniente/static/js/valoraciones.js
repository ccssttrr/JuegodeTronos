/*
 * Valoraciones de una temporada con jQuery + AJAX (E4b - jQuery avanzado)
 * -----------------------------------------------------------------------
 *  - Validación del formulario antes de enviarlo.
 *  - Crear una valoración con $.ajax (POST) sin recargar la página.
 *  - Borrar valoraciones con delegación de eventos (sirve también para
 *    las que se añaden después de cargar la página).
 *  - Actualizar en vivo la media, las estrellas y el contador.
 *  - Efectos: fadeIn, slideUp, animate.
 *  - Contador de caracteres del comentario.
 *  - Los errores de un campo se quitan en cuanto el usuario lo corrige.
 */


$(function () {

    var $form = $("#form-valoracion");
    if ($form.length === 0) {
         return; 
        }       

    var $lista = $("#lista-valoraciones");
    var $aviso = $("#aviso-valoraciones");
    var $sinValoraciones = $("#sin-valoraciones");
   
    var csrftoken = $form.find("[name=csrfmiddlewaretoken]").val();

   
    $("#id_nota").estrellas();

    // Contador de caracteres debajo del comentario
    var $comentario = $form.find("[name=comentario]");
    var $contador = $("<small>", { "class": "contador" }).insertAfter($comentario);

    function contarCaracteres() {
        var n = $comentario.val().length;
        $contador.text(n + " carácter" + (n === 1 ? "" : "es"));
    }
    $comentario.on("input", contarCaracteres);
    contarCaracteres();

    // Si un campo tenía error y el usuario lo cambia, quitamos el error
    $form.on("input change", ".campo-error", function () {
        $(this).removeClass("campo-error");
        $form.find("[data-error=" + this.name + "]").text("");
    });

    // ---------- funciones auxiliares ----------

  
    function mostrarAviso(texto, tipo) {
        $aviso.stop(true, true)
            .text(texto)
            .attr("class", "aviso " + tipo)
            .prop("hidden", false)
            .hide().fadeIn(200)
            .delay(2500).fadeOut(400);
    }

    function limpiarErrores() {
        $form.find("[data-error]").text("");
        $form.find(".campo-error").removeClass("campo-error");
    }

    function mostrarError(campo, texto) {
        $form.find("[data-error=" + campo + "]").text(texto);
        $form.find("[name=" + campo + "]").addClass("campo-error");
    }

    // Actualiza media, estrellas y contador con los datos que devuelve Django
    function actualizarResumen(datos) {
        if (datos.media === null) {
            $("#texto-media").text("Sin valorar");
        } else {
            // Django escribe "4,3" en español: cambiamos el punto por coma
            $("#texto-media").text(datos.media.toFixed(1).replace(".", ",") + " / 5");
        }
        $("#num-valoraciones").text(datos.total);
        $("#resumen-valoracion .estrellas-relleno").animate({ width: datos.porcentaje + "%" }, 400);
        $sinValoraciones.prop("hidden", datos.total > 0);
    }

    // Crea un <li> igual que el de la plantilla.
    // Usamos .text() (como textContent) para que lo que escribe el usuario
    // no se interprete como HTML.
    function crearItem(v) {
        var $li = $("<li>").attr("data-id", v.id);
        $("<strong>").text(v.nombre).appendTo($li);
        $li.append(" · " + v.nota + " / 5 ");
        $("<span>", { "class": "fecha", text: v.fecha }).appendTo($li);
        $li.append(" ");
        
        // Solo los adimin ven el botón de borrar
        if ($lista.data("staff") === 1) {
            $("<button>", {
                type: "button",
                "class": "borrar",
                text: "Borrar",
                "data-url": "/api/valoraciones/" + v.id + "/borrar/"
            }).appendTo($li);
        }
        if (v.comentario) {
            $("<p>").text(v.comentario).appendTo($li);
        }
        return $li;
    }

    // ---------- validación en el cliente ----------

    function validar() {
        limpiarErrores();
        var correcto = true;
        var nombre = $form.find("[name=nombre]").val().trim();
        var nota = Number($form.find("[name=nota]").val());

        if (nombre.length < 2) {
            mostrarError("nombre", "Escribe un nombre (mínimo 2 caracteres).");
            correcto = false;
        }
        if (nota < 1 || nota > 5) {
            mostrarError("nota", "Elige entre 1 y 5 estrellas.");
            correcto = false;
        }
        return correcto;
    }

    // ---------- CREATE: enviar el formulario por AJAX ----------

    $form.on("submit", function (evento) {
        evento.preventDefault();               
        if (!validar()) { return; }

        var $boton = $form.find("button[type=submit]");
        $boton.prop("disabled", true).text("Enviando...");

        $.ajax({
            url: $form.data("api"),            
            method: "POST",
            data: $form.serialize(),           
            dataType: "json"
        })
        .done(function (respuesta) {
            crearItem(respuesta.valoracion).hide().prependTo($lista).fadeIn(500);
            actualizarResumen(respuesta.temporada);
            $form[0].reset();
            $("#id_nota").estrellas("reset");
            contarCaracteres();
            mostrarAviso("¡Gracias por tu valoración!", "exito");
        })
        .fail(function (xhr) {
            
            if (xhr.responseJSON && xhr.responseJSON.errores) {
                $.each(xhr.responseJSON.errores, function (campo, mensajes) {
                    mostrarError(campo, mensajes.join(" "));
                });
            } else {
                mostrarAviso("No se ha podido guardar la valoración.", "fallo");
            }
        })
        .always(function () {
            $boton.prop("disabled", false).text("Valorar");
        });
    });

    // ---------- DELETE: delegación de eventos ----------
    // El manejador está en la <ul>, no en cada botón. Así funciona también
    // con los <li> que se añaden después de cargar la página.

    $lista.on("click", ".borrar", function () {
        var $li = $(this).closest("li");
        if (!confirm("¿Seguro que quieres borrar esta valoración?")) { return; }

        $.post($(this).data("url"), { csrfmiddlewaretoken: csrftoken })
            .done(function (respuesta) {
                $li.slideUp(300, function () { $li.remove(); });
                actualizarResumen(respuesta.temporada);
                mostrarAviso("Valoración borrada.", "exito");
            })
            .fail(function () {
                mostrarAviso("No se ha podido borrar.", "fallo");
            });
    });
});