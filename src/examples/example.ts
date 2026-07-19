interface User {
	name: string;
	age: number;
}

enum Role {
	Admin,
	User,
	Guest
}

function getRole(user: User): Role {
	return Role.User;
}

const alice: User = { name: 'Alice', age: 30 };
console.log(getRole(alice));
