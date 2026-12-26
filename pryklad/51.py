# Моя компанія
# Автор: …
# Допомагав: Gemini

name = "Монстр під ліжком"
tagline = "Спи спокійно — без скрипу!"
mission = "Тихо лагоджу ліжка, поки ти бачиш сни."
client = "людина, у якої скрипить ліжко"

color("#141b33")
draw("""<svg viewBox="0 0 200 200">
  <polygon points="58,68 42,26 76,54" fill="#5e2ca5"/>
  <polygon points="142,68 158,26 124,54" fill="#5e2ca5"/>
  <circle cx="62" cy="112" r="24" fill="#7e3af2"/>
  <circle cx="138" cy="112" r="24" fill="#7e3af2"/>
  <circle cx="100" cy="116" r="56" fill="#8b5cf6"/>
  <circle cx="72" cy="148" r="22" fill="#8b5cf6"/>
  <circle cx="128" cy="148" r="22" fill="#8b5cf6"/>
  <circle cx="100" cy="154" r="28" fill="#8b5cf6"/>
  <circle cx="80" cy="106" r="11" fill="#ffffff"/>
  <circle cx="120" cy="106" r="11" fill="#ffffff"/>
  <circle cx="82" cy="108" r="5" fill="#1f2937"/>
  <circle cx="118" cy="108" r="5" fill="#1f2937"/>
  <circle cx="84" cy="106" r="2" fill="#ffffff"/>
  <circle cx="120" cy="106" r="2" fill="#ffffff"/>
  <path d="M84,126 Q100,140 116,126" fill="none" stroke="#4c1d95" stroke-width="4" stroke-linecap="round"/>
  <rect x="144" y="128" width="12" height="44" rx="4" fill="#9ca3af"/>
  <rect x="132" y="114" width="38" height="18" rx="4" fill="#4b5563"/>
</svg>""")
accent("#c4b5fd")
title(name)
print(tagline)
print("Місія Буркотуна:", mission)
print("Для кого:", client)
print("Наші цінності:")

for i in range(1, 4):
    if i == 1:
        print("1. Тиша — ніякого скрипу вночі.")
    elif i == 2:
        print("2. Чесність — не лякаю, а прикручую.")
    else:
        print("3. Швидкість — до ранку все готово.")

print("Наш стиль:")
print("Кольори: темно-синій і світло-бузковий — як сонна ніч і шерсть Буркотуна.")
print("Голос: дружньо й пошепки, ніби з-під ковдри.")
print("Заборона: ніколи не скажемо «Бу!» — ми ж майстри, а не страшилки.")
