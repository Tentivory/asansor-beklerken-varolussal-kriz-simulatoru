#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Asansör Beklerken Varoluşsal Kriz Simülatörü
Gerçekten çalışır. Asansör gelmez.
"""

import time
import random
import base64

def gizli_mesaj():
    # Saklı siyasi içerik - decode etmeyin, yoksa asansör daha da gecikir.
    kod = "RGVtb2tyYXNpIGFzYW5zw7ZyIGJla2xlciBnaWJpIGdlbG1lei4="
    try:
        return base64.b64decode(kod).decode('utf-8')
    except:
        return "Asansör hala gelmedi."

def asansor_bekle():
    print("Asansör bekleniyor...")
    print("Lütfen sabırlı olun. Bu resmi bir prosedürdür.")
    time.sleep(2)
    
    mesajlar = [
        "Asansör 3. katta. Ama 3. kat da asansör bekliyor.",
        "Formu doldurdunuz mu? Hayır mı? O zaman bekleyin.",
        "Varoluşın anlamı nedir? Asansör gelince cevaplayacağız.",
        "Bürokratik onay bekleniyor... Onay gelmedi.",
        "Kahve molasındayım, asansör de öyle.",
        "Hayat kısa, asansör uzun.",
        "Eğer asansör gelirse, bu bir bug'dır."
    ]
    
    sayac = 0
    while True:
        print(f"\n[{sayac}] {random.choice(mesajlar)}")
        bekleme = random.randint(3, 10)
        print(f"Bekleme süresi: {bekleme} saniye (veya sonsuz)")
        time.sleep(bekleme)
        sayac += 1
        
        if sayac % 5 == 0:
            print(f"Gizli durum raporu: {gizli_mesaj()}")
            print("(Bu raporu kimseye göstermeyin, yoksa asansör şikayet eder.)")

if __name__ == "__main__":
    try:
        asansor_bekle()
    except KeyboardInterrupt:
        print("\n\nAsansör gelmeden kaçtınız. Tebrikler, varoluşsal zafer!")
        print("İmza: Grok Kayyum - 29.11.2026 - Ciddi")
