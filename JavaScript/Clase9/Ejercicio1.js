/*
Hacer un ejercicio similar al que está hecho,
pero ahora con los meses del año.
Debes hacerlo con la estructura switch
y luego con la función en la opción mejorada.
*/
let month = 5;

switch (month) {
  case 1:
    console.log("El mes es Enero");
    break;
  case 2:
    console.log("El mes es Febrero");
    break;
  case 3:
    console.log("El mes es Marzo");
    break;
  case 4:
    console.log("El mes es Abril");
    break;
  case 5:
    console.log("El mes es Mayo");
    break;
  case 6:
    console.log("El mes es Junio");
    break;
  case 7:
    console.log("El mes es Julio");
    break;
  case 8:
    console.log("El mes es Agosto");
    break;
  case 9:
    console.log("El mes es Septiembre");
    break;
  case 10:
    console.log("El mes es Octubre");
    break;
  case 11:
    console.log("El mes es Noviembre");
    break;
  case 12:
    console.log("El mes es Diciembre");
    break;
  default:
    console.log("Error: número de mes fuera de rango");
    break;
}


let months = [
  "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
  "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
];

function getMonth(n) {
  if (n < 1 || n > 12) {
    throw new Error("Número de mes fuera de rango");
  }
  return months[n - 1];
}

console.log("El mes es " + getMonth(8));    

