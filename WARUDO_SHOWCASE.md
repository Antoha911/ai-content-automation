## Warudo / 3D Interactive Scene (Additional Project)

Помимо автоматизации постинга, я разрабатывала интерактивную 3D-сцену в Warudo с использованием нодового программирования (Blueprint).

**Что реализовано:**
- Два VRM-аватара в одной сцене (главный персонаж + NPC).
- Реакция NPC на донаты через Blueprint: `Switch On Integer` → `Sequence` → `Override Character Bone Rotation` (поворот головы) → `Reset`.
- Автоматическое моргание NPC через `BlendShape` + `Delay`.
- Привязка пропов к костям персонажа (Transform Attachment).

**Стек:** Warudo, VRM 0.x, Blueprint (нодовое программирование), OBS (Spout2).