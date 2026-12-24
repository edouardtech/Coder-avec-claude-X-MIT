# ==========================================================
#  Leçon 2 — Mes réponses (1er essai) + corrections de Claude
# ==========================================================

# ===== 1. Le compte à rebours, version while 🚀 — ✅ JUSTE =====
compte = 10
while compte > 0 :
    print(compte)
    compte = compte - 1
print("Decollage")
# 👉 Parfait, réussi tout seul ! Détail : la consigne disait « Décollage ! 🚀 ».

# ===== 2. Le mot de passe 🔐 — ❌ =====
# Mot de passe = ""
# if Mot de passe == "polytechnique":
#     print("Mot de passe correct")
# else :
#     print("Faux")
# 👉 Un nom de variable ne peut pas contenir d'espaces : mot_de_passe.
# 👉 Il manque input() pour demander le mot de passe.
# 👉 if ne vérifie qu'UNE fois : pour redemander, il faut while.

# ===== 3. Le réservoir ⛽ — ✅ (réponse vue) =====
carburant = int(input("Carburant au départ ? "))
secondes = 0
while carburant >= 7:
    carburant = carburant - 7
    secondes = secondes + 1
print("La fusée vole", secondes, "secondes")
print("Il reste", carburant, "litres")
# 👉 Question : pourquoi >= 7 et pas > 7 ?

# ===== 4. Le nombre secret 🎮 — ❌ =====
# secret = 37
# while secret != 37:
#     print("recommence")
#         if secret < 15 :
#             print("Plus grand")
#                  elif :
#                       print("plus petit )
# 👉 Il manque la proposition du joueur (input) : c'est elle qu'on compare au secret.
# 👉 secret vaut 37, donc « secret != 37 » est faux : la boucle ne tourne jamais.
# 👉 Décalages incohérents → IndentationError. if / else doivent être alignés.
# 👉 elif a besoin d'une condition (ici, else suffit). Guillemet non fermé après « plus petit ».

# ===== 5. Syracuse 🔥 — pas encore fait =====


# ==========================================================
#  Leçon 2 (version par niveaux) — essai + corrections
# ==========================================================
# 1 ✅ (while nombre != 6 marche, mais <= 5 est plus sûr)
# 2 ✅ — 3 ✅ — 4 ✅ — 5 ✅ (solution originale : départ à -1)
# 7 ✅ la somme avec l'accumulateur, réussie !

# ===== 6. Le réservoir — ❌ presque =====
# while carburant >= 7 :
#     print(carburant)        👉 ce print en trop affiche le carburant à chaque tour
#     carburant = carburant -7
#     temps = temps + 1

# ===== 8. Le nombre secret — ❌ =====
# while nombre < secret :     👉 nombre ne change jamais dans la boucle → boucle infinie
#     print("Trop petit !")
# while nombre > secret :     👉 une seule boucle suffit : tant que nombre != secret
#     print("Trop grand")
#         else: ...           👉 if / else doivent être DANS la boucle, alignés

# ===== 9. Syracuse — ❌ =====
#     if n % 2 == 0 :
#     n = n//2                👉 cette ligne doit être décalée sous le if
#         else :              👉 else doit être aligné avec le if
#             n = n*3         👉 il manque « + 1 », et il faut afficher chaque n
