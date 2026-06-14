// Tipo String
var nombre = "mauro"; // Tipo Str
console.log(typeof nombre);

//Tipo Numerico
var numero = 3000; 
console.log(typeof numero);

// Tipo Objeto
var objeto = {
    nombre: "mauro",
    apellido: "Torre",
    edad: 30
} 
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