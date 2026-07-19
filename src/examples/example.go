package main

import "fmt"

type User struct {
    Name string
    Age  int
}

func greet(u User) string {
    return fmt.Sprintf("Hello, %s!", u.Name)
}

func main() {
    user := User{Name: "Alice", Age: 30}
    fmt.Println(greet(user))
}