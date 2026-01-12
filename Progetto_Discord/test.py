f = open("usernames.txt", "a", encoding="utf-8")

user = ["Antonio Russo\n", "Leonardo Costa\n", "Gimmy\n", "federica\n", "Michele\n"]


f.writelines(user)

f.close()

f = open("usernames.txt", "r", encoding="utf-8")
print(f.read())






