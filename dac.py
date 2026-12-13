import random

users = ["Admin", "Petrenko", "Ivanov", "Cybulenko", "Kovalenko"]   # 5 users
objects = ["File_1", "File_2", "CD-RW"]                             # 3 objects
bits = {"read": 3, "write": 2, "grant": 1}                          # bit number n

random.seed(2026)
matrix = [[7] * 3 if u == "Admin" else [random.randint(0, 7) for _ in objects]
          for u in users]

def has(value, n):                       # is n-th bit equal to 1?
    return (value // 2 ** (n - 1)) % 2 == 1

def text(v):
    if v == 0: return "Deny"
    if v == 7: return "Full Access"
    names = [name for name, n in (("Read", 3), ("Write", 2), ("Delegate Rights", 1)) if has(v, n)]
    return ", ".join(names)

while True:
    name = input("User: ")
    if name == "exit": break
    if name not in users:
        print("Identification failed. Unknown user.")
        continue
    i = users.index(name)
    print("Identification succeeded. Welcome to the system.\nYour permissions:")
    for j, o in enumerate(objects):
        print(f"  {o}: {text(matrix[i][j])}")
    while True:
        cmd = input("Awaiting your commands> ")
        if cmd in ("read", "write"):
            j = int(input("Which object is the operation performed on? ")) - 1
            ok = has(matrix[i][j], bits[cmd])
            print("Operation succeeded." if ok else "Operation denied. You do not have permission to perform this action.")
        elif cmd == "grant":
            j = int(input("For which object is the right being granted? ")) - 1
            r = bits[input("Which right is being granted? ")]
            k = users.index(input("To which user is the right being granted? "))
            if has(matrix[i][j], 1) and has(matrix[i][j], r):
                if not has(matrix[k][j], r):
                    matrix[k][j] += 2 ** (r - 1)
                print("Operation succeeded.")
            else:
                print("Operation denied. You do not have permission to perform this action.")
        elif cmd == "matrix" and name == "Admin":      # admin sees the whole table
            for u, row in zip(users, matrix):
                print(u.ljust(10), [f"{v} ({text(v)})" for v in row])
        elif cmd == "quit":
            print(f"Session for user {name} ended. Goodbye!")
            break
