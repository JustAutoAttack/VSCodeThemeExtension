// Comment
const PI = 3.14;

class Circle {
	constructor(radius) {
		this.radius = radius;
	}
	area() {
		return PI * this.radius ** 2;
	}
}

export function greet(name) {
	return `Hello, ${name}`;
}

let circle = new Circle(5);
console.log(greet('Alice'), circle.area());
