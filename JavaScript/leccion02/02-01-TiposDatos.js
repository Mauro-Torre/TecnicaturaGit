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

// Tipo de dato undefined
var x;
console.log(typeof x);

x = undefined;
console.log(typeof x);

// null: significa ausencia de valor
var y = null;//null no es un tipo de dato, pero su origen es de tipo "object"
console.log(typeof y); 

// Tipo de dato Array y empty String
var autos = ["BMW", "Audi", "Volvo", "Mercedes"];
console.log(autos);
console.log(typeof autos); // Preguntamos que tipo de dato es:

var z = "";
console.log(z); // esto es una cadena vacia
console.log(typeof z);


