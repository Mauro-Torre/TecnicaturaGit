var nombre = "jose";
var apellido = " Montes";
var nombreCompleto = nombre + " " + apellido; // Concatenacion de cadenas
console.log(nombreCompleto);
var nombreCompleto2 = "Mauro" + " " + "Torre";
console.log(nombreCompleto2);
var juntos = nombre + 219; // Lee de izquierda a derecha siguiendo la cadena lee el num como str
console.log(juntos);
juntos = nombre + (78 + 17); // Aqui se puede diferenciar a traves de los parentesis
console.log(juntos); 
juntos = 78 + 17 + nombre;
console.log(juntos);

nombre += apellido; // Tercera concatenacion usando el eperador simplificado
console.log(nombre);

// Hoy ya no se usa var se utiliza let y const
let nombre2 = "Pedro";
console.log(nombre2);

const apellido2 = "Perez";
// apellido2 = "Perez"; una constante no puede ser modificada
console.log(apellido2);

let x, y; // Se pueden declarar varias variables en una sola linea
x = 17, y = 21; // Se pueden asignar valores a varias variables en una sola linea
let z = x + y; // Se asigna el valor de la operacion
console.log(z);

let _1num = 31; // No utilizar numeros iniciar el nombre de una variable
let rompiendo = "rompe"; // No utilizar palabras reservadas para variable

console.log(_1num);
console.log(rompiendo);