from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champ_id, name, base_hp, base_atk):
        super().__init__()
        self._champ_id = champ_id
        self._name = name
        self._base_hp = base_hp
        self._base_atk = base_atk

    @abstractmethod
    def calculate_skill_damage(self):
        pass
    
    @abstractmethod
    def get_stat_info(self):        
        pass
    
    def get_combat_power(self):
        return self._base_hp + self.calculate_skill_damage() * 1.5
    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
    def __gt__(self, other):
        return self.get_combat_power()>other.get_combat_power()

class Warrior(Champion):                          
    def __init__(self, champ_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champ_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus
    def get_stat_info(self):
        return f"Armor:{self.shield_bonus}"
    def calculate_skill_damage(self):
        return self._base_atk * 2 + self.shield_bonus
class Mage(Champion):
    def __init__(self, champ_id, name, base_hp, base_atk,ability_power):
        super().__init__(champ_id, name, base_hp, base_atk)
        self.ability_power=ability_power
    def get_stat_info(self):
        return f"Mana:{self.ability_power}"
    def calculate_skill_damage(self):
        return self._base_atk*self.ability_power
champion_pool = [
    Warrior("WAR01", "Rikkei Knight",  1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage   ("MAG01", "Rikkei Wizard",  800,  500, 250),
]
def display(pool):
    if not pool:
        print("Bể tướng hiện không có quân cờ nào.")
        return

    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(f"'-' * 101")
    print(f"{'Mã':<7}| {'Tên tướng':<21}| {'Hệ':<9}| {'HP':<6}| {'ATK':<6}| {'Chỉ số riêng':<18}| {'Chiến lực'}")
    print(f"'-' * 101")
    for c in pool:
        faction = type(c).__name__
        power   = int(c.get_combat_power())
        print(
            f"{c._champ_id:<7}| {c._name:<21}| {faction:<9}| "
            f"{c._base_hp:<6}| {c._base_atk:<6}| {c.get_stat_info():<18}| {power}"
        )
def add_champion(pool):
    print("\n--- THÊM QUÂN TƯỚNG MỚI ---")
    print("1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ tướng: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ!")
        return

    faction = "WARRIOR" if choice == "1" else "MAGE"
    print(f"\n--- TẠO TƯỚNG {faction} ---")
    id=input('Nhập mã tướng').strip().upper()
    for c in pool:
        if c._champ_id==id:
            print('Mã tướng đã bị trùng')
            return
    name = input("Nhập tên tướng: ").strip()
    try:
        base_hp=input('Nhập máu tối đa của tướng').strip()
        if base_hp<=0:
            base_hp=100
            print('HP không được âm .Đặt là 100')
    except ValueError:
        base_hp=100
    try:
        base_atk = int(input("Nhập ATK: "))
        if base_atk <= 0:
            base_atk = 100
            print("ATK không hợp lệ, đặt mặc định: 100")
    except ValueError:
        base_atk = 100
        print("ATK không hợp lệ, đặt mặc định: 100")

    if choice == "1":
        try:
            shield_bonus = int(input("Nhập Armor: "))
            if shield_bonus <= 0:
                shield_bonus = 0
        except ValueError:
            shield_bonus = 0
        new_champ = Warrior(id, name, base_hp, base_atk, shield_bonus)
    else:
        try:
            mana_bonus = int(input("Nhập Mana: "))
            if mana_bonus <= 0:
                mana_bonus = 0
        except ValueError:
            mana_bonus = 0
        new_champ = Mage(id, name, base_hp, base_atk, mana_bonus)

    pool.append(new_champ)
    print(f"\nThêm tướng {faction} thành công!")
    print(f"Mã: {new_champ._champ_id} | Tên: {new_champ._name} | Chiến lực: {int(new_champ.get_combat_power())}")
def find_champion(pool, champ_id):
    for c in pool:
        if c._champ_id == champ_id:
            return c
    return None


def compare_champions(pool):
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")

    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

    c1 = find_champion(pool, id1)
    c2 = find_champion(pool, id2)

    if not c1:
        print(f"Mã tướng [{id1}] không hợp lệ, bỏ qua!")
        return
    if not c2:
        print(f"Mã tướng [{id2}] không hợp lệ, bỏ qua!")
        return

    f1 = type(c1).__name__
    f2 = type(c2).__name__
    p1 = int(c1.get_combat_power())
    p2 = int(c2.get_combat_power())

    print("\nThông tin so sánh:")
    print(f"{c1._champ_id} - {c1._name:<20} | Hệ: {f1:<8} | Chiến lực: {p1}")
    print(f"{c2._champ_id} - {c2._name:<20} | Hệ: {f2:<8} | Chiến lực: {p2}")

    print("\nKết quả: ", end="")
    if c1 > c2:
        print(f"{c1._champ_id} - {c1._name} mạnh hơn {c2._champ_id} - {c2._name}.")
    elif c2 > c1:
        print(f"{c2._champ_id} - {c2._name} mạnh hơn {c1._champ_id} - {c1._name}.")
    else:
        print(f"{c1._name} và {c2._name} có chiến lực ngang nhau!")
def count_total_combat(pool):
    champ_list=input("Nhập mã danh sách tướng cách nhau bởi dấu phẩy")
    id_list=[x.strip().upper for x in champ_list.split(",")]
    team=[]
    for id in id_list:
        found=find_champion(pool,id)
        if not found:
            print(f"Mã tướng [{id}] không hợp lệ, bỏ qua!")
        else:
            team.append(found)

    if not team:
        print("Không có tướng hợp lệ nào trong đội hình!")
        return
    print('Danh sách đội hình')
    total=0
    for i, c in enumerate(team, 1):
        power = int(c.get_combat_power())
        total = total + c   # Dùng __add__
        print(f"{i}. {c._champ_id} - {c._name} | Chiến lực: {power}")
    print(f"\nTổng chiến lực đội hình: {int(total)}")
while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỂ TƯỚNG =====")
        print("1. Hiển thị bể tướng")
        print("2. Thêm quân cờ mới")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực đội hình")
        print("5. Thoát")

        choice = input("Chọn chức năng: ").strip()

        match choice:
            case "1":
                display_champion_pool(champion_pool)
            case "2":
                add_champion(champion_pool)
            case "3":
                compare_champions(champion_pool)
            case "4":
                calculate_team_power(champion_pool)
            case "5":
                print("Thoát hệ thống. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại!")