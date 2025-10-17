from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["peopleDB"]
users = db["users"]

users.delete_many({})

users_data = [
    {"name": "Петр", "hobbies": ["футбол", "шахматы", "чтение"]},
    {"name": "Иван", "hobbies": ["шахматы", "рисование"]},
    {"name": "Мария", "hobbies": ["чтение", "танцы"]}
]
users.insert_many(users_data)

print("Пользователи, у которых есть хобби 'футбол':")
for user in users.find({"hobbies": "футбол"}, {"_id": 0, "name": 1, "hobbies": 1}):
    print(f"- {user['name']} → {', '.join(user['hobbies'])}")

users.update_many({}, {"$addToSet": {"hobbies": "программирование"}})

users.update_many({}, {"$pull": {"hobbies": "чтение"}})

print("\nОбновлённый список пользователей:")
for user in users.find({}, {"_id": 0, "name": 1, "hobbies": 1}):
    print(f"- {user['name']} → {', '.join(user['hobbies'])}")

client.close()
print("\n✅ Готово!")
