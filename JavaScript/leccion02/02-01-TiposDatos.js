// Tipos de datos en JavaScript
/*
La sintaxis en lo que es comentarios
es muy similar a la de Java 
realmente diriamos que indentica
*/

var nombre = "mauro"; // Tipo Str
console.log(typeof nombre);

var numero = 3000; // Tipo Numerico
console.log(typeof numero);

var objeto = {
    nombre: "mauro",
    apellido: "Torre",
    edad: 30
} // Tipo Objeto
console.log(objeto);

// Tipo de dato Boolean
var bandera = true;
console.log(bandera);

// Tipo de dato Funcion
function miFuncion(){}
console.log(typeof miFuncion);

// Tipo de dato Symbol
var simbolo = Symbol("Mi simbolo");
console.log(simbolo);

// Tipo de dato clase
class Persona {
    constructor(nombre, apellido){
        this.nombre = nombre;
        this.apellido = apellido;
    }
}
console.log(typeof Persona);