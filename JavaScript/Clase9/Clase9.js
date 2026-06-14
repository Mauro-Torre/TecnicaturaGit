// Evitar repetir tu codigo
// Dry Don't Repeat Yourself

let days = 1;
switch (days) {
  case 1:
    console.log("El día es Lunes");
    break;
  case 2:
    console.log("El día es Martes");
    break;
  case 3:
    console.log("El día es Miércoles");
    break;
  case 4:
    console.log("El día es Jueves");
    break;
  case 5:
    console.log("El día es Viernes");
    break;
  case 6:
    console.log("El día es Sábado");
    break;
  case 7:
    console.log("El día es Domingo");
    break;
  default:
    console.log("Día no válido");
}

// Esta es la version mejorada 
let days2 = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"];
function getDay(n) {
  if (n < 1 || n > 7) {
    throw new Error("Número de día fuera de rango");
  }
  return days2[n - 1];
}
console.log("El día es " + getDay(5));