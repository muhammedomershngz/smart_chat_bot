import json

with open("train-v1.1.json", "r", encoding="utf-8") as f:
    squad = json.load(f)

yeni_db = {"sorular": []}

for konu in squad["data"]:
    for paragraf in konu["paragraphs"]:
        for qa in paragraf["qas"]:
            soru = qa["question"]
            if qa["answers"]:
                cevap = qa["answers"][0]["text"]
                yeni_db["sorular"].append({
                    "soru": soru,
                    "cevap": cevap
                })

with open("db.json", "w", encoding="utf-8") as f:
    json.dump(yeni_db, f, ensure_ascii=False, indent=2)

print(f"Dönüştürme tamamlandı. Toplam {len(yeni_db['sorular'])} soru yüklendi.")




