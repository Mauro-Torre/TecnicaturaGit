// Ejercicio 2: hora del dia
let horaDia = 19;
let mensaje;
if (horaDia >= 6 && horaDia < 12) {
    mensaje = "Buenos días";
}
else if (horaDia >= 12 && horaDia < 18) {
    mensaje = "Buenas tardes";
}
else if (horaDia >= 18 && horaDia < 24) {
    mensaje = "Buenas noches";
}
else {
    mensaje = "Hora no válida";
}
console.log(mensaje);