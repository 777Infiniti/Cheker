import random
import time

def magic_spell():
    spells = ["Абракадабра!", "Экспеллиармус!", "Люмос!", "Алохомора!"]
    print("🔮 Произношу заклинание...")
    time.sleep(1)
    print(random.choice(spells))
    print("✨ Готово!")

magic_spell()