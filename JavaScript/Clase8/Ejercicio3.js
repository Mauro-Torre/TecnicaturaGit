switch(mes) {
    case 1: case 2: case 12:
        console.log("Estamos en invierno");
        break;
    case 3: case 4: case 5:
        console.log("Estamos en primavera");
        break;
    case 6: case 7: case 8:
        console.log("Estamos en verano");
        break;
    case 9: case 10: case 11:
        console.log("Estamos en otoño");
        break;  
    default:
        console.log("Mes no válido");
}
console.log("La estación del año es: " + estacion);