// Comment
struct User {
    name: String,
    age: u32,
}

enum Role {
    Admin,
    User,
    Guest,
}

fn greet(user: &User) -> String {
    format!("Hello, {}", user.name)
}

fn main() {
    let alice = User {
        name: "Alice".into(),
        age: 30,
    };
    println!("{}", greet(&alice));
}
