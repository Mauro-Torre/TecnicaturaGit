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
