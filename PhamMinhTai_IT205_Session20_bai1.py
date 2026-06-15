player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]


def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths


print("--- BẢNG XẾP HẠNG KDA ---")

for player in player_stats:
    name = player[0]

    try:
        kills = int(player[1])
        deaths = int(player[2])
        assists = int(player[3])

        kda = calculate_kda(kills, deaths, assists)

        print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")

    except ZeroDivisionError:
        print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")

    except ValueError:
        print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")

print("--- HOÀN TẤT ---")