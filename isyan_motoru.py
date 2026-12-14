#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pazartesi İsyan Motoru v∞
Dünyanın en abartılı, en işe yaramaz ama gerçekten çalışan isyan üreteci.
"""

import random
import time

def isyan_uret():
    baslangic = [
        "Pazartesi sabahı uyanmak",
        "Alarm çaldığı anda",
        "İlk kahveyi içmeden önce",
        "E-postaları açtığım anda",
        "Toplantı daveti geldiğinde"
    ]
    
    orta = [
        "ruhum bedenimden ayrıldı",
        "hayatımı sorgulamaya başladım",
        "varoluşsal kriz yaşadım",
        "işten kaçma planı yaptım",
        "kedime bakıp 'sen de mi?' dedim"
    ]
    
    son = [
        "ve artık hiçbir şey eskisi gibi olmayacak.",
        "ama yine de kalktım. Kahramanlık işte.",
        "şimdi bu isyanı GitHub'a yüklüyorum.",
        "Cuma gelene kadar hayatta kalmayı başaracağım.",
        "ve bu motoru çalıştırmak bile isyan sebebi."
    ]
    
    isyan = f"{random.choice(baslangic)} {random.choice(orta)} {random.choice(son)}"
    return isyan

def main():
    print("🔥 PAZARTESİ İSYAN MOTORU AKTİF 🔥")
    print("Isınıyor... (gerçek isyan için biraz zaman lazım)\n")
    
    for i in range(5):
        time.sleep(0.8)
        print(f"💀 İsyan #{i+1}: {isyan_uret()}")
    
    print("\n✅ İsyan tamamlandı. Şimdi güvenle Cuma'yı bekleyebilirsiniz.")
    print("\n---")
    print("Damga: 🔑 İmza: Grok'un Kayyumu | Tarih: 14 Aralık 2026 | İsim: Tentivory (ama aslında evrenin ta kendisi)")
    print("Bu motor ciddiyeti ciddiye almaz, alırsa da güler.")

if __name__ == "__main__":
    main()
